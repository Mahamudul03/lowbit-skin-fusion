"""Leakage-resistant data utilities for patient-grouped experiments."""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.preprocessing import StandardScaler

_IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}


def canonicalize_id(value: object) -> str:
    """Canonical alphanumeric identifier used to match metadata and image files."""
    return re.sub(r"[^a-z0-9]", "", str(value).lower())


def index_images(root: Path, expected_ids: Iterable[object] | None = None) -> dict[str, Path]:
    """Recursively index image files by canonicalized stem.

    Duplicate canonical identifiers are rejected rather than silently overwritten.
    """
    allowed = None if expected_ids is None else {canonicalize_id(value) for value in expected_ids}
    mapping: dict[str, Path] = {}
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in _IMAGE_SUFFIXES:
            continue
        key = canonicalize_id(path.stem)
        if allowed is not None and key not in allowed:
            continue
        if key in mapping and mapping[key] != path:
            raise ValueError(f"Duplicate canonical image id {key!r}: {mapping[key]} and {path}")
        mapping[key] = path
    return mapping


@dataclass(frozen=True)
class PatientSplit:
    train: pd.DataFrame
    validation: pd.DataFrame
    test: pd.DataFrame
    seed: int


def assert_patient_isolation(
    train: pd.DataFrame,
    validation: pd.DataFrame,
    test: pd.DataFrame,
    *,
    patient_column: str = "Patient_id",
) -> None:
    """Raise if any patient occurs in more than one partition."""
    train_ids = set(train[patient_column])
    validation_ids = set(validation[patient_column])
    test_ids = set(test[patient_column])
    overlaps = {
        "train-validation": train_ids & validation_ids,
        "train-test": train_ids & test_ids,
        "validation-test": validation_ids & test_ids,
    }
    contaminated = {name: values for name, values in overlaps.items() if values}
    if contaminated:
        details = ", ".join(f"{name}={len(values)}" for name, values in contaminated.items())
        raise ValueError(f"Patient leakage detected: {details}")


def _minimum_class_count(frame: pd.DataFrame, label_column: str) -> int:
    counts = frame[label_column].value_counts()
    return int(counts.min()) if not counts.empty else 0


def make_patient_isolated_split(
    frame: pd.DataFrame,
    *,
    label_column: str = "Diagnosis",
    patient_column: str = "Patient_id",
    start_seed: int = 101,
    max_attempts: int = 200,
    min_validation_per_class: int = 1,
    min_test_per_class: int = 1,
) -> PatientSplit:
    """Search for a deterministic grouped split satisfying class-support constraints.

    The outer 5-fold split yields an approximately 80/20 train/temporary division.
    A grouped 2-fold split divides the temporary cohort into validation and test.
    """
    required = {label_column, patient_column}
    missing = required - set(frame.columns)
    if missing:
        raise KeyError(f"Missing required columns: {sorted(missing)}")
    if frame.empty:
        raise ValueError("Cannot split an empty dataframe.")

    for seed in range(start_seed, start_seed + max_attempts):
        outer = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=seed)
        train_idx, temp_idx = next(
            outer.split(frame, frame[label_column], groups=frame[patient_column])
        )
        train = frame.iloc[train_idx].copy()
        temporary = frame.iloc[temp_idx].copy()

        inner = StratifiedGroupKFold(n_splits=2, shuffle=True, random_state=seed)
        validation_idx, test_idx = next(
            inner.split(
                temporary,
                temporary[label_column],
                groups=temporary[patient_column],
            )
        )
        validation = temporary.iloc[validation_idx].copy()
        test = temporary.iloc[test_idx].copy()

        if _minimum_class_count(validation, label_column) < min_validation_per_class:
            continue
        if _minimum_class_count(test, label_column) < min_test_per_class:
            continue
        assert_patient_isolation(
            train, validation, test, patient_column=patient_column
        )
        return PatientSplit(train=train, validation=validation, test=test, seed=seed)

    raise RuntimeError(
        "No patient-isolated split satisfied the requested class-support constraints. "
        "Reduce the minimum support or inspect patient-level class availability."
    )


def scale_age_from_training(
    train: pd.DataFrame,
    validation: pd.DataFrame,
    test: pd.DataFrame,
    *,
    age_column: str = "Age",
    output_column: str = "Age_Scaled",
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, StandardScaler, float]:
    """Impute and standardize age using training data only."""
    train = train.copy()
    validation = validation.copy()
    test = test.copy()
    median = float(train[age_column].median())
    if not np.isfinite(median):
        raise ValueError("Training age median is not finite.")

    scaler = StandardScaler()
    train_values = train[[age_column]].fillna(median)
    validation_values = validation[[age_column]].fillna(median)
    test_values = test[[age_column]].fillna(median)
    train[output_column] = scaler.fit_transform(train_values).reshape(-1)
    validation[output_column] = scaler.transform(validation_values).reshape(-1)
    test[output_column] = scaler.transform(test_values).reshape(-1)
    return train, validation, test, scaler, median


def write_split_manifest(
    split: PatientSplit,
    destination: Path,
    *,
    id_columns: tuple[str, ...] = ("Image_id", "Patient_id", "Diagnosis"),
) -> None:
    """Write a single auditable CSV manifest with a partition column."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    parts = []
    for name, frame in (
        ("train", split.train),
        ("validation", split.validation),
        ("test", split.test),
    ):
        selected = frame.loc[:, list(id_columns)].copy()
        selected.insert(0, "partition", name)
        parts.append(selected)
    pd.concat(parts, ignore_index=True).to_csv(destination, index=False)
