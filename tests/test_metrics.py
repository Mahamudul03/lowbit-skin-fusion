from __future__ import annotations

import numpy as np

from lowbit_skin_fusion.metrics import (
    compute_classification_metrics,
    patient_bootstrap_interval,
)


def test_classification_metrics_perfect_predictions() -> None:
    labels = np.array([0, 1, 2, 0, 1, 2])
    probabilities = np.eye(3)[labels] * 0.9 + 0.1 / 3
    metrics = compute_classification_metrics(labels, probabilities)
    assert metrics.accuracy == 1.0
    assert metrics.macro_f1 == 1.0
    assert metrics.auc_ovr_macro == 1.0


def test_patient_bootstrap_returns_interval() -> None:
    labels = np.array([0, 0, 1, 1, 0, 1])
    probabilities = np.array(
        [
            [0.9, 0.1],
            [0.8, 0.2],
            [0.2, 0.8],
            [0.3, 0.7],
            [0.6, 0.4],
            [0.4, 0.6],
        ]
    )
    patients = np.array(["a", "a", "b", "b", "c", "c"])

    def accuracy(y_true: np.ndarray, y_prob: np.ndarray) -> float:
        return float(np.mean(y_true == y_prob.argmax(axis=1)))

    interval = patient_bootstrap_interval(
        labels, probabilities, patients, accuracy, resamples=50, seed=3
    )
    assert interval.estimate == 1.0
    assert interval.lower <= interval.estimate <= interval.upper
    assert interval.successful_resamples == 50
