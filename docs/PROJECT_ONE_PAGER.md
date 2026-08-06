# Project One-Pager

## Project

**Precision Stress Testing of Image–Age Fusion Bottlenecks for Skin Disease Classification**

## Researchers

- **Mahamudul Hasan** — Department of Statistics, Begum Rokeya University, Rangpur, Bangladesh
- **Md. Bipul Hossen** — Associate Professor, Department of Statistics, Begum Rokeya University, Rangpur, Bangladesh

## Core question

> How far can the numerical precision of a 256-dimensional image–age fusion representation be reduced before patient-isolated, class-balanced performance becomes unacceptable?

## Why it matters

Resource-efficient models could support constrained computing environments, but compression may preserve overall accuracy while damaging uncommon disease classes. A responsible study must therefore measure macro-F1, per-class recall, calibration, uncertainty, and leakage—not only aggregate accuracy.

## System

A pretrained vision backbone encodes a clinical image. A small MLP encodes normalized age. Their features are fused into a 256-dimensional representation and passed through one of five precision conditions: FP32, FP16 AMP, INT8-like fake quantization, naive three-bit fake quantization, or a TurboQuant-inspired transform-residual three-bit-style operator.

## Current contribution

1. A reliability-focused research framing for low-precision multimodal representations.
2. A patient-grouped, leakage-audited evaluation framework.
3. Reusable PyTorch code for matched precision studies across multiple backbones.
4. An evidence registry that separates supported, unverified, and invalid results.
5. A reproducible software package with tests, CI, provenance, data/model cards, and publication protocols.

## Innovation boundary

The project does not claim invention of rotation-based quantization, Hadamard transforms, centroid quantization, one-bit residual correction, or TurboQuant. The current novelty is methodological and experimental. A future algorithmic study will explore class-reliability-aware adaptive bit allocation under an average bit budget, after comparison with related class-based and mixed-precision methods.

## Preliminary observation

Phase-specific outputs suggest that FP16 and INT8-like bottleneck discretization retain more class-balanced performance than aggressive three-bit approximation. The three-bit condition preserves meaningful ranking information but has substantially lower macro-F1. These phases used different test cohorts, so no controlled superiority claim is permitted.

## Publication-critical next step

Use one immutable patient manifest and compare all precision conditions with identical training policies, repeated seeds, patient-level confidence intervals, calibration, class-level degradation, ablations, and fixed-hardware systems measurements.

## Portfolio value

- **Research:** problem formulation, hypothesis development, statistical evaluation, integrity, and a clear future research agenda.
- **Engineering:** modular software, tests, CI, typed configuration, experiment tracking, reproducibility, and failure analysis.
- **Impact:** efficient multimodal learning with explicit attention to underrepresented classes and deployment constraints.
