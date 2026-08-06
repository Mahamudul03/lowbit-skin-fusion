# Research Gap Matrix

This matrix reflects a **scoping search completed on 6 August 2026**. It is not a systematic review and cannot establish that no related work exists.

| Literature area | What prior work already establishes | Boundary for this project | Remaining defensible question |
|---|---|---|---|
| Multimodal dermatology | Images and patient metadata can be fused and may improve classification performance. | Image–age fusion itself is not novel. | How does precision reduction at the shared fusion representation affect reliability? |
| Standard neural quantization | QAT and integer-oriented inference methods are mature research areas. | INT8 or low-bit simulation is not novel by itself. | Which precision level remains acceptable under patient grouping and class imbalance? |
| Rotation-based quantization | QuaRot, SpinQuant, and related work use rotations or Hadamard structure to reduce outlier-related quantization error. | Hadamard transformation cannot be claimed as a new component. | Does a rotated fusion bottleneck have different class-specific failure behavior in multimodal medical learning? |
| TurboQuant and residual correction | TurboQuant combines scalar/vector quantization after rotation with one-bit residual correction. | The historical TurboQ-Link operator overlaps materially with prior art and is described as inspired by it. | Does this adaptation outperform ordinary three-bit quantization at a trainable medical fusion bottleneck? |
| Class-based and mixed-precision quantization | Prior work assigns bit widths using class-related importance or learned sensitivity. | “Class-aware bit allocation” alone is not enough for novelty. | Can a method directly preserve class-specific margins or worst-class reliability under an average fusion-bit budget? |
| Skin-image data quality | Duplicate lesions/images and non-independent splits can inflate evaluation. | Patient or lesion isolation is an evaluation requirement, not an algorithmic invention. | How much do leakage-resistant splits change the apparent precision trade-off? |
| Medical-AI reporting | CLAIM 2024, TRIPOD+AI, and STARD-AI emphasize transparent design, evaluation, and reporting. | A well-documented repository is necessary but not scientific novelty. | Can the study meet reporting and reproducibility standards while exposing precision-specific risks? |

## Candidate contribution statement

> This work provides a reproducible framework for stress testing the precision of a compact image–age fusion representation under patient-isolated and minority-class-sensitive evaluation. It characterizes how aggregate discrimination, class-balanced performance, and class-specific recall change across matched precision conditions.

## Claims that are not currently defensible

- first three-bit skin-disease model;
- first use of Hadamard transforms for quantization;
- invention of centroid-plus-residual-sign quantization;
- complete three-bit neural network;
- demonstrated storage, latency, or energy savings;
- clinical diagnostic readiness;
- superiority over TurboQuant, QuaRot, SpinQuant, or class-based quantization.

## Algorithmic opportunity

A stronger future contribution may be a constrained adaptive fusion quantizer that explicitly penalizes minority-class margin loss. The novelty would need to lie in the exact objective, allocation mechanism, theoretical or empirical guarantee, and demonstrated advantage over existing class-based and mixed-precision methods.
