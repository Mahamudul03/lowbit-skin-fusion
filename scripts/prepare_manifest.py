#!/usr/bin/env python3
"""Create a patient-isolated, train-scaled manifest from metadata and images."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from lowbit_skin_fusion.data import (
    canonicalize_id,
    index_images,
    make_patient_isolated_split,
    scale_age_from_training,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--metadata", type=Path, required=True)
    parser.add_argument("--image-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("data/split_manifest.csv"))
    parser.add_argument("--summary", type=Path, default=Path("data/split_summary.json"))
    parser.add_argument("--start-seed", type=int, default=101)
    parser.add_argument("--min-validation-per-class", type=int, default=1)
    parser.add_argument("--min-test-per-class", type=int, default=5)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    frame = pd.read_csv(args.metadata)
    required = {"Image_id", "Patient_id", "Diagnosis", "Age"}
    missing = required - set(frame.columns)
    if missing:
        raise KeyError(f"Metadata is missing required columns: {sorted(missing)}")

    image_map = index_images(args.image_root, frame["Image_id"])
    frame["canonical_image_id"] = frame["Image_id"].map(canonicalize_id)
    frame = frame[frame["canonical_image_id"].isin(image_map)].copy()
    frame["image_path"] = frame["canonical_image_id"].map(lambda key: str(image_map[key]))

    split = make_patient_isolated_split(
        frame,
        start_seed=args.start_seed,
        min_validation_per_class=args.min_validation_per_class,
        min_test_per_class=args.min_test_per_class,
    )
    train, validation, test, scaler, age_median = scale_age_from_training(
        split.train, split.validation, split.test
    )

    output_frames = []
    for partition, partition_frame in (
        ("train", train),
        ("validation", validation),
        ("test", test),
    ):
        selected = partition_frame[
            [
                "Image_id",
                "Patient_id",
                "Diagnosis",
                "Age",
                "Age_Scaled",
                "image_path",
            ]
        ].copy()
        selected.insert(0, "partition", partition)
        output_frames.append(selected)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    pd.concat(output_frames, ignore_index=True).to_csv(args.output, index=False)

    summary = {
        "split_seed": split.seed,
        "age_median_from_training": age_median,
        "age_scaler_mean": scaler.mean_.tolist(),
        "age_scaler_scale": scaler.scale_.tolist(),
        "partitions": {
            name: {
                "images": int(len(partition_frame)),
                "patients": int(partition_frame["Patient_id"].nunique()),
                "class_support": partition_frame["Diagnosis"].value_counts().to_dict(),
            }
            for name, partition_frame in (
                ("train", train),
                ("validation", validation),
                ("test", test),
            )
        },
    }
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"Wrote {args.output} and {args.summary}")


if __name__ == "__main__":
    main()
