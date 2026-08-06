"""Typed YAML configuration loading."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


@dataclass(frozen=True)
class ExperimentConfig:
    name: str
    seed: int
    backbone: str
    precision: str
    metadata_dim: int
    bottleneck_dim: int
    num_classes: int
    batch_size: int
    epochs: int
    learning_rate: float
    weight_decay: float

    @classmethod
    def from_mapping(cls, values: dict[str, Any]) -> "ExperimentConfig":
        return cls(
            name=str(values["name"]),
            seed=int(values["seed"]),
            backbone=str(values["model"]["backbone"]),
            precision=str(values["model"]["precision"]),
            metadata_dim=int(values["model"]["metadata_dim"]),
            bottleneck_dim=int(values["model"]["bottleneck_dim"]),
            num_classes=int(values["model"]["num_classes"]),
            batch_size=int(values["training"]["batch_size"]),
            epochs=int(values["training"]["epochs"]),
            learning_rate=float(values["training"]["learning_rate"]),
            weight_decay=float(values["training"]["weight_decay"]),
        )


def load_experiment_config(path: Path) -> ExperimentConfig:
    with path.open("r", encoding="utf-8") as handle:
        values = yaml.safe_load(handle)
    if not isinstance(values, dict):
        raise ValueError("Experiment configuration must be a YAML mapping.")
    return ExperimentConfig.from_mapping(values)
