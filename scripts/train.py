#!/usr/bin/env python3
"""Train one matched-split precision condition from a YAML configuration."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from dataclasses import asdict
from pathlib import Path

import numpy as np
import pandas as pd
import torch
import yaml
from sklearn.metrics import accuracy_score, f1_score
from sklearn.utils.class_weight import compute_class_weight
from torch import nn
from torch.optim import AdamW
from torch.optim.lr_scheduler import CosineAnnealingLR
from torch.utils.data import DataLoader

from lowbit_skin_fusion.datasets import ImageAgeDataset, imagenet_transform
from lowbit_skin_fusion.engine import (
    checkpoint_payload,
    evaluate,
    predict,
    save_checkpoint,
    train_one_epoch,
)
from lowbit_skin_fusion.losses import LogitAdjustedFocalLoss
from lowbit_skin_fusion.metrics import patient_bootstrap_interval
from lowbit_skin_fusion.models import FusionModelConfig, ImageAgeFusionModel
from lowbit_skin_fusion.reproducibility import environment_report, seed_everything


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, default=Path("data/split_manifest.csv"))
    parser.add_argument("--output-dir", type=Path, default=Path("artifacts"))
    parser.add_argument("--device", choices=("auto", "cpu", "cuda"), default="auto")
    parser.add_argument("--num-workers", type=int, default=0)
    parser.add_argument("--dry-run", action="store_true", help="run one training batch and stop")
    return parser.parse_args()



def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def git_commit() -> str | None:
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            cwd=Path(__file__).resolve().parents[1],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (FileNotFoundError, subprocess.CalledProcessError):
        return None


def resolve_device(choice: str) -> torch.device:
    if choice == "auto":
        return torch.device("cuda" if torch.cuda.is_available() else "cpu")
    if choice == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA requested but unavailable.")
    return torch.device(choice)


def main() -> None:
    args = parse_args()
    raw_config = yaml.safe_load(args.config.read_text(encoding="utf-8"))
    manifest_sha256 = file_sha256(args.manifest)
    raw_config.setdefault("provenance", {})["manifest_sha256"] = manifest_sha256
    raw_config["provenance"]["code_commit"] = git_commit()
    seed = int(raw_config["seed"])
    seed_everything(seed)
    device = resolve_device(args.device)

    manifest = pd.read_csv(args.manifest)
    required_partitions = {"train", "validation", "test"}
    if set(manifest["partition"].unique()) != required_partitions:
        raise ValueError("Manifest must contain exactly train, validation, and test partitions.")
    labels = sorted(str(value) for value in manifest["Diagnosis"].unique())
    label_map = {label: index for index, label in enumerate(labels)}

    model_config = FusionModelConfig(
        backbone=raw_config["model"]["backbone"],
        num_classes=int(raw_config["model"]["num_classes"]),
        metadata_dim=int(raw_config["model"]["metadata_dim"]),
        bottleneck_dim=int(raw_config["model"]["bottleneck_dim"]),
        dropout=float(raw_config["model"]["dropout"]),
        quantizer=raw_config["model"]["quantizer"],
        pretrained=bool(raw_config["model"]["pretrained"]),
    )
    if model_config.num_classes != len(label_map):
        raise ValueError(
            f"Config requests {model_config.num_classes} classes but manifest has {len(label_map)}."
        )

    batch_size = int(raw_config["training"]["batch_size"])
    datasets = {
        partition: ImageAgeDataset(
            manifest[manifest["partition"] == partition],
            label_map,
            transform=imagenet_transform(training=partition == "train"),
            metadata_dim=model_config.metadata_dim,
        )
        for partition in required_partitions
    }
    loaders = {
        partition: DataLoader(
            dataset,
            batch_size=batch_size,
            shuffle=partition == "train",
            num_workers=args.num_workers,
            pin_memory=device.type == "cuda",
        )
        for partition, dataset in datasets.items()
    }

    train_targets = manifest.loc[manifest["partition"] == "train", "Diagnosis"].map(label_map)
    target_array = train_targets.to_numpy(dtype=np.int64)
    classes = np.arange(len(label_map))
    class_weights = compute_class_weight("balanced", classes=classes, y=target_array)
    priors = np.bincount(target_array, minlength=len(label_map)) / len(target_array)
    criterion: nn.Module = LogitAdjustedFocalLoss(
        torch.tensor(class_weights, dtype=torch.float32),
        torch.tensor(priors, dtype=torch.float32),
        tau=float(raw_config["loss"]["tau"]),
        gamma=float(raw_config["loss"]["gamma"]),
    ).to(device)

    model = ImageAgeFusionModel(model_config).to(device)
    optimizer = AdamW(
        model.parameters(),
        lr=float(raw_config["training"]["learning_rate"]),
        weight_decay=float(raw_config["training"]["weight_decay"]),
    )
    epochs = 1 if args.dry_run else int(raw_config["training"]["epochs"])
    scheduler = CosineAnnealingLR(optimizer, T_max=epochs, eta_min=1e-6)
    use_amp = raw_config["model"]["precision"] == "fp16_amp"
    scaler = torch.amp.GradScaler("cuda", enabled=use_amp and device.type == "cuda")

    experiment_name = str(raw_config["name"])
    checkpoint_path = args.output_dir / "checkpoints" / f"{experiment_name}.pt"
    report_path = args.output_dir / "reports" / f"{experiment_name}.json"
    best_macro_f1 = -1.0
    history = []

    for epoch in range(1, epochs + 1):
        loss = train_one_epoch(
            model,
            loaders["train"],
            optimizer,
            criterion,
            device,
            use_amp=use_amp,
            scaler=scaler,
        )
        validation = evaluate(model, loaders["validation"], device, use_amp=use_amp)
        history.append(
            {"epoch": epoch, "train_loss": loss, "validation": asdict(validation)}
        )
        print(
            f"epoch={epoch:03d} loss={loss:.5f} "
            f"val_macro_f1={validation.macro_f1:.4f}"
        )
        if validation.macro_f1 > best_macro_f1:
            best_macro_f1 = validation.macro_f1
            save_checkpoint(
                checkpoint_payload(
                    model=model,
                    optimizer=optimizer,
                    epoch=epoch,
                    validation_metrics=validation,
                    config=raw_config,
                    label_map=label_map,
                ),
                checkpoint_path,
            )
        scheduler.step()
        if args.dry_run:
            break

    checkpoint = torch.load(checkpoint_path, map_location=device, weights_only=False)
    model.load_state_dict(checkpoint["model_state_dict"])
    test_metrics = evaluate(model, loaders["test"], device, use_amp=use_amp)
    test_labels, test_probabilities, test_patients = predict(
        model, loaders["test"], device, use_amp=use_amp
    )
    bootstrap_resamples = int(raw_config.get("evaluation", {}).get("bootstrap_resamples", 2000))
    confidence = float(raw_config.get("evaluation", {}).get("confidence", 0.95))
    class_indices = list(range(len(label_map)))

    accuracy_interval = patient_bootstrap_interval(
        test_labels,
        test_probabilities,
        test_patients,
        lambda labels, probabilities: float(
            accuracy_score(labels, probabilities.argmax(axis=1))
        ),
        resamples=bootstrap_resamples,
        confidence=confidence,
        seed=seed,
    )
    macro_f1_interval = patient_bootstrap_interval(
        test_labels,
        test_probabilities,
        test_patients,
        lambda labels, probabilities: float(
            f1_score(
                labels,
                probabilities.argmax(axis=1),
                labels=class_indices,
                average="macro",
                zero_division=0,
            )
        ),
        resamples=bootstrap_resamples,
        confidence=confidence,
        seed=seed,
    )
    report = {
        "experiment": experiment_name,
        "environment": environment_report(),
        "manifest_sha256": manifest_sha256,
        "code_commit": raw_config["provenance"]["code_commit"],
        "config": raw_config,
        "label_map": label_map,
        "best_epoch": checkpoint["epoch"],
        "test_metrics": asdict(test_metrics),
        "patient_bootstrap": {
            "accuracy": asdict(accuracy_interval),
            "macro_f1": asdict(macro_f1_interval),
            "confidence": confidence,
        },
        "history": history,
        "claim_boundary": (
            "Fake bottleneck quantization only; checkpoint tensors are not packed low-bit values."
        ),
    }
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report["test_metrics"], indent=2))


if __name__ == "__main__":
    main()
