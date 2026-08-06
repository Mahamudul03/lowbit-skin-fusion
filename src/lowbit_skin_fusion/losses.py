"""Loss functions used by the notebook experiments."""

from __future__ import annotations

import torch
from torch import Tensor, nn
from torch.nn import functional as F


class LogitAdjustedFocalLoss(nn.Module):
    """Class-weighted focal loss with prior-based logit adjustment."""

    def __init__(
        self,
        class_weights: Tensor,
        class_priors: Tensor,
        *,
        tau: float = 1.0,
        gamma: float = 2.0,
    ) -> None:
        super().__init__()
        if class_weights.ndim != 1 or class_priors.ndim != 1:
            raise ValueError("class_weights and class_priors must be one-dimensional.")
        if class_weights.shape != class_priors.shape:
            raise ValueError("class_weights and class_priors must have the same shape.")
        self.register_buffer("class_weights", class_weights.float())
        self.register_buffer("class_priors", class_priors.float())
        self.tau = tau
        self.gamma = gamma

    def forward(self, logits: Tensor, targets: Tensor) -> Tensor:
        adjusted = logits + self.tau * torch.log(self.class_priors + 1e-12)
        cross_entropy = F.cross_entropy(
            adjusted,
            targets,
            reduction="none",
            weight=self.class_weights,
        )
        focal_weight = (1.0 - torch.exp(-cross_entropy)) ** self.gamma
        return (focal_weight * cross_entropy).mean()
