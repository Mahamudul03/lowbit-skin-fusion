# Related Work and Novelty Boundary

## Current conclusion

The historical “TurboQ-Link” implementation should not be presented as a wholly original quantization primitive. Its structure materially overlaps with established rotation-based quantization and with TurboQuant’s two-stage quantization plus one-bit residual correction. The public code therefore uses the descriptive name **transform-residual three-bit-style quantizer** and retains the historical class name only as a compatibility alias.

## Prior-art areas

### Multimodal dermatology

Prior studies combine clinical or dermoscopic images with patient metadata. Image–age fusion is therefore an application choice, not an algorithmic novelty.

### Rotation-based low-bit quantization

QuaRot and SpinQuant demonstrate that orthogonal rotations, including Hadamard structure, can reduce outlier-related quantization error. A Hadamard transform cannot be claimed as new.

### TurboQuant

TurboQuant rotates high-dimensional vectors, applies coordinate-wise quantization, and uses a one-bit transform of the residual to correct distortion. The notebook operator uses closely related elements: normalization, Hadamard transforms, four fixed centroids, a residual-sign reconstruction, norm restoration, and a straight-through estimator.

### Class-based and mixed-precision quantization

Existing work already allocates bits using class-related importance or learned sensitivity. A future adaptive method must contribute more than the phrase “class-aware quantization”; it must define a distinct objective or allocation mechanism and show an advantage under controlled baselines.

### Leakage and medical-AI reporting

Patient or lesion isolation is important because duplicate or related images can cross partitions. CLAIM, TRIPOD+AI, and STARD-AI provide relevant reporting expectations. These are quality requirements rather than algorithmic novelty.

## Defensible current gap

> The precision robustness of a compact multimodal medical fusion representation, evaluated under patient isolation and class-balanced reliability criteria, appears less systematically characterized than whole-model accuracy or generic quantization efficiency.

This is a candidate gap based on a scoping review and must be updated through a structured literature review before submission.

## Current contribution

- a reliability-focused formulation of precision reduction;
- a matched experimental framework at a shared image–age bottleneck;
- patient-grouped and leakage-audited evaluation;
- class-balanced and class-specific analysis;
- auditable, reproducible research software.

## Future algorithmic opportunity

A candidate method could allocate bits adaptively while penalizing class-specific margin loss under an average bit budget. The contribution would need to be established relative to class-based quantization, mixed-precision search, distillation, and worst-group or fairness-aware compression.

## Required evidence for any method claim

- matched naive three-bit baseline;
- centroid-only, transform-only, and residual-only ablations;
- repeated seeds and patient-level intervals;
- distortion, calibration, and per-class metrics;
- overhead and actual packed deployment evidence;
- current systematic literature comparison.

## Key references

- TurboQuant: https://arxiv.org/abs/2504.19874
- QuaRot: https://arxiv.org/abs/2404.00456
- SpinQuant: https://arxiv.org/abs/2405.16406
- Class-Based Quantization for Neural Networks: https://doi.org/10.23919/DATE56975.2023.10137171
- Multimodal Skin Lesion Classification Using Deep Learning: https://doi.org/10.1111/exd.13777
- Dermatology dataset quality and leakage analysis: https://doi.org/10.1038/s41597-025-04382-5
