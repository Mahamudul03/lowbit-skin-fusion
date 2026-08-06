from __future__ import annotations

import pytest
import torch

from lowbit_skin_fusion.quantization import (
    SymmetricFakeQuantizer,
    TransformResidual3BitQuantizer,
    generate_hadamard_matrix,
)


def test_hadamard_is_orthonormal() -> None:
    matrix = generate_hadamard_matrix(16)
    identity = matrix @ matrix.T
    assert torch.allclose(identity, torch.eye(16), atol=1e-6)


def test_hadamard_rejects_non_power_of_two() -> None:
    with pytest.raises(ValueError, match="power of two"):
        generate_hadamard_matrix(12)


def test_transform_residual_shape_finite_and_ste_gradient() -> None:
    torch.manual_seed(7)
    values = torch.randn(4, 256, requires_grad=True)
    quantizer = TransformResidual3BitQuantizer(256)
    output = quantizer(values)
    assert output.shape == values.shape
    assert torch.isfinite(output).all()
    output.sum().backward()
    assert values.grad is not None
    assert torch.allclose(values.grad, torch.ones_like(values))


def test_transform_residual_rejects_wrong_feature_dimension() -> None:
    quantizer = TransformResidual3BitQuantizer(256)
    with pytest.raises(ValueError, match="Expected shape"):
        quantizer(torch.randn(2, 128))


def test_symmetric_fake_quantizer_uses_ste() -> None:
    values = torch.tensor([[-1.0, -0.2, 0.4, 1.0]], requires_grad=True)
    output = SymmetricFakeQuantizer(bits=3)(values)
    assert output.shape == values.shape
    output.sum().backward()
    assert torch.allclose(values.grad, torch.ones_like(values))
