"""Class-balanced evaluation and patient-level bootstrap confidence intervals."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray
from sklearn.metrics import accuracy_score, f1_score, recall_score, roc_auc_score

FloatArray = NDArray[np.float64]
IntArray = NDArray[np.int64]


@dataclass(frozen=True)
class ClassificationMetrics:
    accuracy: float
    macro_f1: float
    weighted_f1: float
    macro_recall: float
    auc_ovr_macro: float | None
    per_class_recall: tuple[float, ...]


def compute_classification_metrics(
    labels: IntArray,
    probabilities: FloatArray,
) -> ClassificationMetrics:
    """Compute metrics from integer labels and class probabilities."""
    labels = np.asarray(labels)
    probabilities = np.asarray(probabilities)
    if labels.ndim != 1:
        raise ValueError("labels must be one-dimensional.")
    if probabilities.ndim != 2 or probabilities.shape[0] != labels.shape[0]:
        raise ValueError("probabilities must have shape [samples, classes].")
    predictions = probabilities.argmax(axis=1)
    classes = np.arange(probabilities.shape[1])
    try:
        auc: float | None = float(
            roc_auc_score(labels, probabilities, multi_class="ovr", labels=classes)
        )
    except ValueError:
        auc = None
    per_class = recall_score(
        labels, predictions, labels=classes, average=None, zero_division=0
    )
    return ClassificationMetrics(
        accuracy=float(accuracy_score(labels, predictions)),
        macro_f1=float(f1_score(labels, predictions, average="macro", zero_division=0)),
        weighted_f1=float(
            f1_score(labels, predictions, average="weighted", zero_division=0)
        ),
        macro_recall=float(
            recall_score(labels, predictions, average="macro", zero_division=0)
        ),
        auc_ovr_macro=auc,
        per_class_recall=tuple(float(value) for value in per_class),
    )


@dataclass(frozen=True)
class BootstrapInterval:
    estimate: float
    lower: float
    upper: float
    successful_resamples: int


def patient_bootstrap_interval(
    labels: IntArray,
    probabilities: FloatArray,
    patient_ids: NDArray[np.str_],
    metric: Callable[[IntArray, FloatArray], float],
    *,
    resamples: int = 2000,
    confidence: float = 0.95,
    seed: int = 42,
) -> BootstrapInterval:
    """Bootstrap a metric by resampling patients, not individual images."""
    labels = np.asarray(labels)
    probabilities = np.asarray(probabilities)
    patient_ids = np.asarray(patient_ids)
    if not (len(labels) == len(probabilities) == len(patient_ids)):
        raise ValueError("labels, probabilities, and patient_ids must have equal length.")
    if not 0 < confidence < 1:
        raise ValueError("confidence must be between zero and one.")
    if resamples < 1:
        raise ValueError("resamples must be positive.")

    unique_patients = np.unique(patient_ids)
    index_by_patient = {
        patient: np.flatnonzero(patient_ids == patient) for patient in unique_patients
    }
    rng = np.random.default_rng(seed)
    samples: list[float] = []
    for _ in range(resamples):
        selected = rng.choice(unique_patients, size=len(unique_patients), replace=True)
        indices = np.concatenate([index_by_patient[patient] for patient in selected])
        try:
            value = float(metric(labels[indices], probabilities[indices]))
        except ValueError:
            continue
        if np.isfinite(value):
            samples.append(value)

    if not samples:
        raise RuntimeError("No valid bootstrap resamples were produced.")
    alpha = (1.0 - confidence) / 2.0
    return BootstrapInterval(
        estimate=float(metric(labels, probabilities)),
        lower=float(np.quantile(samples, alpha)),
        upper=float(np.quantile(samples, 1.0 - alpha)),
        successful_resamples=len(samples),
    )
