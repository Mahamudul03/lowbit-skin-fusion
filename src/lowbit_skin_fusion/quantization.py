"""Quantizers used at the 256-dimensional image-age fusion bottleneck.

The implementations in this module are *fake quantizers*: they simulate low-bit
representations during the forward pass while retaining floating-point tensors
and a straight-through estimator (STE) for gradient propagation. They do not
pack weights or activations into a deployable low-bit binary format.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import torch
from torch import Tensor, nn


def _is_power_of_two(value: int) -> bool:
    return value > 0 and (value & (value - 1)) == 0


def generate_hadamard_matrix(dim: int, *, dtype: torch.dtype = torch.float32) -> Tensor:
    """Return an orthonormal Sylvester Hadamard matrix.

    Args:
        dim: Matrix dimension. Must be a positive power of two.
        dtype: Floating-point dtype for the returned tensor.

    Raises:
        ValueError: If ``dim`` is not a positive power of two.
    """
    if not _is_power_of_two(dim):
        raise ValueError(f"Hadamard dimension must be a positive power of two; got {dim}.")

    matrix = torch.ones((1, 1), dtype=dtype)
    while matrix.shape[0] < dim:
        top = torch.cat((matrix, matrix), dim=1)
        bottom = torch.cat((matrix, -matrix), dim=1)
        matrix = torch.cat((top, bottom), dim=0)
    return matrix / math.sqrt(dim)


class IdentityQuantizer(nn.Module):
    """No-op quantizer used for FP32/FP16 control conditions."""

    def forward(self, values: Tensor) -> Tensor:
        return values


class SymmetricFakeQuantizer(nn.Module):
    """Per-sample symmetric fake quantizer with an STE.

    This module is suitable for controlled INT8 or naive low-bit bottleneck
    ablations. It quantizes only the supplied activation tensor; it does not
    quantize model parameters.
    """

    def __init__(self, bits: int = 8, eps: float = 1e-8) -> None:
        super().__init__()
        if bits < 2 or bits > 16:
            raise ValueError(f"bits must be in [2, 16]; got {bits}.")
        self.bits = bits
        self.eps = eps
        self.qmax = (1 << (bits - 1)) - 1
        self.qmin = -self.qmax

    def forward(self, values: Tensor) -> Tensor:
        if values.ndim < 2:
            raise ValueError("Expected a batch-first tensor with at least two dimensions.")
        max_abs = values.detach().abs().amax(dim=-1, keepdim=True).clamp_min(self.eps)
        scale = max_abs / float(self.qmax)
        integer = torch.clamp(torch.round(values / scale), self.qmin, self.qmax)
        reconstructed = integer * scale
        return values + (reconstructed - values).detach()


@dataclass(frozen=True)
class TransformResidualDiagnostics:
    """Optional distortion statistics for a quantized batch."""

    cosine_similarity: float
    normalized_mse: float
    norm_ratio: float


class TransformResidual3BitQuantizer(nn.Module):
    """TurboQuant-inspired transform-residual 3-bit-style fake quantizer.

    The forward path preserves the supplied notebook implementation while making
    the prior-art boundary explicit. It is inspired by rotation-based vector
    quantization and residual sign correction; it is not presented as a new
    quantization primitive.

    The operator:

    1. L2-normalize each fusion vector.
    2. Rotate it with an orthonormal Hadamard matrix.
    3. Assign each coordinate to one of four fixed centroids (2-bit index).
    4. Rotate the residual in a second Hadamard basis and retain its sign
       (1-bit direction signal).
    5. Reconstruct, invert the transform, restore the input norm, and use an
       STE so upstream layers can adapt during training.

    "3-bit" describes the conceptual per-coordinate code (2-bit centroid plus
    1-bit residual sign). The output remains a floating-point tensor and no
    packed low-bit checkpoint is produced.
    """

    def __init__(self, dim: int = 256, eps: float = 1e-8) -> None:
        super().__init__()
        if not _is_power_of_two(dim):
            raise ValueError(f"dim must be a positive power of two; got {dim}.")
        self.dim = dim
        self.eps = eps

        hadamard = generate_hadamard_matrix(dim)
        self.register_buffer("h", hadamard)
        self.register_buffer("s", hadamard.clone())

        sigma = 1.0 / math.sqrt(dim)
        centroids = torch.tensor((-1.51, -0.453, 0.453, 1.51), dtype=torch.float32) * sigma
        self.register_buffer("centroids", centroids)

    def _reconstruct(self, values: Tensor) -> Tensor:
        if values.ndim != 2 or values.shape[1] != self.dim:
            raise ValueError(
                f"Expected shape [batch, {self.dim}], received {tuple(values.shape)}."
            )

        norm = torch.linalg.vector_norm(values, dim=1, keepdim=True).clamp_min(self.eps)
        normalized = values / norm
        transformed = normalized @ self.h

        distances = (transformed.unsqueeze(-1) - self.centroids).abs()
        coarse = self.centroids[distances.argmin(dim=-1)]

        residual = transformed - coarse
        residual_norm = torch.linalg.vector_norm(residual, dim=1, keepdim=True).clamp_min(
            self.eps
        )
        rotated_residual = residual @ self.s
        residual_sign = torch.where(rotated_residual >= 0, 1.0, -1.0)

        # This scale intentionally matches the original notebook implementation.
        residual_approximation = (
            math.sqrt(math.pi / 2.0)
            * (residual_norm / float(self.dim))
            * (residual_sign @ self.s.T)
        )
        reconstructed = ((coarse + residual_approximation) @ self.h.T) * norm
        return reconstructed

    def forward(self, values: Tensor) -> Tensor:
        reconstructed = self._reconstruct(values)
        return values + (reconstructed - values).detach()

    @torch.no_grad()
    def diagnostics(self, values: Tensor) -> TransformResidualDiagnostics:
        """Measure distortion without changing the training graph."""
        reconstructed = self._reconstruct(values)
        cosine = torch.nn.functional.cosine_similarity(values, reconstructed, dim=1).mean()
        mse = torch.mean((values - reconstructed) ** 2)
        power = torch.mean(values**2).clamp_min(self.eps)
        norm_ratio = (
            torch.linalg.vector_norm(reconstructed, dim=1)
            / torch.linalg.vector_norm(values, dim=1).clamp_min(self.eps)
        ).mean()
        return TransformResidualDiagnostics(
            cosine_similarity=float(cosine.cpu()),
            normalized_mse=float((mse / power).cpu()),
            norm_ratio=float(norm_ratio.cpu()),
        )


# Backward-compatible aliases for the historical notebook terminology.
# New code and public documentation should use TransformResidual3BitQuantizer.
TurboQLinkDiagnostics = TransformResidualDiagnostics
TurboQLink3BitQuantizer = TransformResidual3BitQuantizer
