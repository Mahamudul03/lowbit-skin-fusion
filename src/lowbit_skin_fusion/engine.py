"""Minimal training and evaluation engine shared by scripts."""

from __future__ import annotations

from contextlib import nullcontext
from dataclasses import asdict
from pathlib import Path
from typing import Any

import numpy as np
import torch
from torch import Tensor, nn
from torch.utils.data import DataLoader

from .metrics import ClassificationMetrics, compute_classification_metrics


def _autocast_context(device: torch.device, enabled: bool):
    if enabled and device.type == "cuda":
        return torch.autocast(device_type="cuda", dtype=torch.float16)
    return nullcontext()


def train_one_epoch(
    model: nn.Module,
    loader: DataLoader,
    optimizer: torch.optim.Optimizer,
    criterion: nn.Module,
    device: torch.device,
    *,
    use_amp: bool,
    scaler: torch.amp.GradScaler | None,
) -> float:
    model.train()
    total_loss = 0.0
    total_examples = 0
    for images, metadata, labels, _patient_ids in loader:
        images = images.to(device, non_blocking=True)
        metadata = metadata.to(device, non_blocking=True)
        labels = labels.to(device, non_blocking=True)
        optimizer.zero_grad(set_to_none=True)
        with _autocast_context(device, use_amp):
            logits, _representation = model(images, metadata)
            loss = criterion(logits, labels)
        if scaler is not None and use_amp and device.type == "cuda":
            scaler.scale(loss).backward()
            scaler.step(optimizer)
            scaler.update()
        else:
            loss.backward()
            optimizer.step()
        batch_size = labels.shape[0]
        total_loss += float(loss.detach().cpu()) * batch_size
        total_examples += batch_size
    return total_loss / max(total_examples, 1)


@torch.no_grad()
def predict(
    model: nn.Module,
    loader: DataLoader,
    device: torch.device,
    *,
    use_amp: bool,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    model.eval()
    labels: list[Tensor] = []
    probabilities: list[Tensor] = []
    patient_ids: list[str] = []
    for images, metadata, batch_labels, batch_patients in loader:
        images = images.to(device, non_blocking=True)
        metadata = metadata.to(device, non_blocking=True)
        with _autocast_context(device, use_amp):
            logits, _representation = model(images, metadata)
        labels.append(batch_labels.cpu())
        probabilities.append(torch.softmax(logits.float(), dim=1).cpu())
        patient_ids.extend(str(value) for value in batch_patients)
    return (
        torch.cat(labels).numpy(),
        torch.cat(probabilities).numpy(),
        np.asarray(patient_ids),
    )


def evaluate(
    model: nn.Module,
    loader: DataLoader,
    device: torch.device,
    *,
    use_amp: bool,
) -> ClassificationMetrics:
    labels, probabilities, _patient_ids = predict(model, loader, device, use_amp=use_amp)
    return compute_classification_metrics(labels, probabilities)


def checkpoint_payload(
    *,
    model: nn.Module,
    optimizer: torch.optim.Optimizer,
    epoch: int,
    validation_metrics: ClassificationMetrics,
    config: dict[str, Any],
    label_map: dict[str, int],
) -> dict[str, Any]:
    return {
        "format_version": 1,
        "epoch": epoch,
        "model_state_dict": model.state_dict(),
        "optimizer_state_dict": optimizer.state_dict(),
        "validation_metrics": asdict(validation_metrics),
        "config": config,
        "label_map": label_map,
    }


def save_checkpoint(payload: dict[str, Any], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    torch.save(payload, path)
