"""PyTorch datasets for manifest-driven image-age experiments."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pandas as pd
import torch
from PIL import Image
from torch import Tensor
from torch.utils.data import Dataset
from torchvision import transforms


def imagenet_transform(*, training: bool, image_size: int = 224) -> Callable[[Image.Image], Tensor]:
    operations: list[Callable] = [transforms.Resize((image_size, image_size))]
    if training:
        operations.extend(
            [
                transforms.RandomHorizontalFlip(),
                transforms.RandomRotation(10),
            ]
        )
    operations.extend(
        [
            transforms.ToTensor(),
            transforms.Normalize(
                mean=(0.485, 0.456, 0.406),
                std=(0.229, 0.224, 0.225),
            ),
        ]
    )
    return transforms.Compose(operations)


class ImageAgeDataset(Dataset[tuple[Tensor, Tensor, Tensor, str]]):
    """Dataset driven entirely by an immutable split manifest."""

    def __init__(
        self,
        frame: pd.DataFrame,
        label_map: dict[str, int],
        *,
        transform: Callable[[Image.Image], Tensor],
        metadata_dim: int = 1,
        image_column: str = "image_path",
        age_column: str = "Age_Scaled",
        label_column: str = "Diagnosis",
        patient_column: str = "Patient_id",
    ) -> None:
        required = {image_column, age_column, label_column, patient_column}
        missing = required - set(frame.columns)
        if missing:
            raise KeyError(f"Manifest is missing columns: {sorted(missing)}")
        if metadata_dim < 1:
            raise ValueError("metadata_dim must be at least one.")
        self.frame = frame.reset_index(drop=True).copy()
        self.label_map = label_map
        self.transform = transform
        self.metadata_dim = metadata_dim
        self.image_column = image_column
        self.age_column = age_column
        self.label_column = label_column
        self.patient_column = patient_column

    def __len__(self) -> int:
        return len(self.frame)

    def __getitem__(self, index: int) -> tuple[Tensor, Tensor, Tensor, str]:
        row = self.frame.iloc[index]
        image = Image.open(Path(row[self.image_column])).convert("RGB")
        image_tensor = self.transform(image)
        metadata = torch.zeros(self.metadata_dim, dtype=torch.float32)
        metadata[0] = float(row[self.age_column])
        label = torch.tensor(self.label_map[str(row[self.label_column])], dtype=torch.long)
        return image_tensor, metadata, label, str(row[self.patient_column])
