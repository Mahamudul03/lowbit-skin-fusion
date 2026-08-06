"""Research utilities for low-bit multimodal fusion experiments."""

from .quantization import (
    IdentityQuantizer,
    SymmetricFakeQuantizer,
    TransformResidual3BitQuantizer,
    TurboQLink3BitQuantizer,
    generate_hadamard_matrix,
)

__all__ = [
    "IdentityQuantizer",
    "SymmetricFakeQuantizer",
    "TransformResidual3BitQuantizer",
    "TurboQLink3BitQuantizer",
    "generate_hadamard_matrix",
]
__version__ = "0.2.0"
