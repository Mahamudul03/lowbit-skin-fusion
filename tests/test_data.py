from __future__ import annotations

import pandas as pd
import pytest

from lowbit_skin_fusion.data import (
    assert_patient_isolation,
    canonicalize_id,
    make_patient_isolated_split,
    scale_age_from_training,
)


def synthetic_frame() -> pd.DataFrame:
    rows = []
    for class_index in range(6):
        for patient_index in range(12):
            patient = f"c{class_index}-p{patient_index}"
            for image_index in range(2):
                rows.append(
                    {
                        "Image_id": f"{patient}-{image_index}",
                        "Patient_id": patient,
                        "Diagnosis": f"class-{class_index}",
                        "Age": 20 + class_index * 5 + patient_index,
                    }
                )
    return pd.DataFrame(rows)


def test_canonicalize_id() -> None:
    assert canonicalize_id(" Image-01_A ") == "image01a"


def test_patient_split_is_isolated_and_reproducible() -> None:
    frame = synthetic_frame()
    first = make_patient_isolated_split(frame, start_seed=9, min_test_per_class=1)
    second = make_patient_isolated_split(frame, start_seed=9, min_test_per_class=1)
    assert first.seed == second.seed
    assert set(first.train["Image_id"]) == set(second.train["Image_id"])
    assert_patient_isolation(first.train, first.validation, first.test)


def test_patient_isolation_detects_leakage() -> None:
    frame = synthetic_frame()
    with pytest.raises(ValueError, match="Patient leakage"):
        assert_patient_isolation(frame.iloc[:2], frame.iloc[:2], frame.iloc[2:4])


def test_age_scaler_fits_training_only() -> None:
    train = pd.DataFrame({"Age": [10.0, 20.0, 30.0]})
    validation = pd.DataFrame({"Age": [100.0]})
    test = pd.DataFrame({"Age": [200.0]})
    scaled_train, scaled_validation, scaled_test, scaler, median = scale_age_from_training(
        train, validation, test
    )
    assert median == 20.0
    assert abs(float(scaled_train["Age_Scaled"].mean())) < 1e-8
    assert scaler.mean_[0] == 20.0
    assert scaled_validation["Age_Scaled"].iloc[0] > 0
    assert scaled_test["Age_Scaled"].iloc[0] > scaled_validation["Age_Scaled"].iloc[0]
