"""Modular image-age fusion model definitions."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

import torch
from torch import Tensor, nn
from torchvision import models

from .quantization import (
    IdentityQuantizer,
    SymmetricFakeQuantizer,
    TransformResidual3BitQuantizer,
)

BackboneName = Literal[
    "efficientnet_b0",
    "resnet50",
    "densenet121",
    "mobilenet_v3_large",
    "vit_b_16",
]
QuantizerName = Literal["identity", "int8", "naive3", "transform_residual3", "turboq3"]


@dataclass(frozen=True)
class FusionModelConfig:
    backbone: BackboneName = "efficientnet_b0"
    num_classes: int = 6
    metadata_dim: int = 1
    bottleneck_dim: int = 256
    dropout: float = 0.5
    quantizer: QuantizerName = "identity"
    pretrained: bool = False


def _weights(enabled: bool, enum: object) -> object | None:
    return enum.DEFAULT if enabled else None


class VisualBackbone(nn.Module):
    """Torchvision backbone with its classifier replaced by an identity map."""

    def __init__(self, name: BackboneName, *, pretrained: bool = False) -> None:
        super().__init__()
        self.name = name
        if name == "efficientnet_b0":
            model = models.efficientnet_b0(
                weights=_weights(pretrained, models.EfficientNet_B0_Weights)
            )
            model.classifier = nn.Identity()
            self.out_dim = 1280
        elif name == "resnet50":
            model = models.resnet50(weights=_weights(pretrained, models.ResNet50_Weights))
            model.fc = nn.Identity()
            self.out_dim = 2048
        elif name == "densenet121":
            model = models.densenet121(weights=_weights(pretrained, models.DenseNet121_Weights))
            model.classifier = nn.Identity()
            self.out_dim = 1024
        elif name == "mobilenet_v3_large":
            model = models.mobilenet_v3_large(
                weights=_weights(pretrained, models.MobileNet_V3_Large_Weights)
            )
            model.classifier = nn.Identity()
            self.out_dim = 960
        elif name == "vit_b_16":
            model = models.vit_b_16(weights=_weights(pretrained, models.ViT_B_16_Weights))
            model.heads = nn.Identity()
            self.out_dim = 768
        else:  # pragma: no cover - guarded by Literal, retained for runtime safety
            raise ValueError(f"Unsupported backbone: {name}")
        self.backbone = model

    def forward(self, images: Tensor) -> Tensor:
        return self.backbone(images)


def build_quantizer(name: QuantizerName, dim: int) -> nn.Module:
    if name == "identity":
        return IdentityQuantizer()
    if name == "int8":
        return SymmetricFakeQuantizer(bits=8)
    if name == "naive3":
        return SymmetricFakeQuantizer(bits=3)
    if name in {"transform_residual3", "turboq3"}:
        return TransformResidual3BitQuantizer(dim=dim)
    raise ValueError(f"Unsupported quantizer: {name}")


class ImageAgeFusionModel(nn.Module):
    """Image and age encoder with a precision-modified fusion bottleneck."""

    def __init__(self, config: FusionModelConfig) -> None:
        super().__init__()
        if config.metadata_dim < 1:
            raise ValueError("metadata_dim must be at least one.")
        if config.num_classes < 2:
            raise ValueError("num_classes must be at least two.")
        self.config = config
        self.visual_branch = VisualBackbone(config.backbone, pretrained=config.pretrained)
        self.metadata_branch = nn.Sequential(
            nn.Linear(config.metadata_dim, 64),
            nn.BatchNorm1d(64),
            nn.GELU(),
            nn.Dropout(config.dropout),
            nn.Linear(64, 32),
            nn.BatchNorm1d(32),
            nn.GELU(),
            nn.Dropout(config.dropout),
        )
        self.fusion_projection = nn.Sequential(
            nn.Linear(self.visual_branch.out_dim + 32, config.bottleneck_dim),
            nn.BatchNorm1d(config.bottleneck_dim),
            nn.GELU(),
            nn.Dropout(config.dropout),
        )
        self.quantizer = build_quantizer(config.quantizer, config.bottleneck_dim)
        self.classifier = nn.Linear(config.bottleneck_dim, config.num_classes)

    def forward(self, images: Tensor, metadata: Tensor) -> tuple[Tensor, Tensor]:
        visual = self.visual_branch(images)
        tabular = self.metadata_branch(metadata)
        fused = self.fusion_projection(torch.cat((visual, tabular), dim=1))
        quantized = self.quantizer(fused)
        return self.classifier(quantized), quantized
