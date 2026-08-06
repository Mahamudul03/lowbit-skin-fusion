#!/usr/bin/env python3
"""Run the transform-residual quantizer on synthetic vectors and report distortion."""

from __future__ import annotations

import argparse
from dataclasses import asdict
import json

import torch

from lowbit_skin_fusion.quantization import TransformResidual3BitQuantizer


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch-size", type=int, default=32)
    parser.add_argument("--dim", type=int, default=256)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    torch.manual_seed(args.seed)
    values = torch.randn(args.batch_size, args.dim, requires_grad=True)
    quantizer = TransformResidual3BitQuantizer(args.dim)
    quantized = quantizer(values)
    quantized.square().mean().backward()
    report = asdict(quantizer.diagnostics(values.detach()))
    report["gradient_is_finite"] = bool(torch.isfinite(values.grad).all())
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
