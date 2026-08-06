# Claims and Evidence Registry

Use this file before writing a README, CV bullet, scholarship application, supervisor email, preprint, or manuscript.

| Claim | Status | Evidence | Approved wording |
|---|---|---|---|
| Phase notebooks used patient grouping | Supported | Grouped split code and overlap assertions | “Phase experiments used patient-grouped partitions.” |
| Every precision phase used one identical test set | Not supported | Test sizes and split definitions differ | Do not claim; rerun from one frozen manifest. |
| FP16 is promising | Preliminary | Strong phase-specific outputs, but a different cohort from FP32 | “FP16 showed encouraging phase-specific performance.” |
| INT8-like fusion discretization retained useful information | Preliminary | EfficientNet-B0 phase output: 0.8154 macro-F1 and 0.9848 AUC | “The bottleneck retained substantial information under INT8-like fake quantization.” |
| The transform-residual three-bit-style condition retained ranking information | Preliminary | Phase outputs show AUC above 0.94 with lower macro-F1 | “The low-bit representation remained informative, but class-balanced decisions degraded.” |
| The transform-residual operator is a wholly new quantization primitive | Not supported | Material overlap with rotation-based quantization and TurboQuant residual correction | “A TurboQuant-inspired adaptation at a trainable image–age fusion bottleneck.” |
| The transform-residual condition is superior to ordinary three-bit quantization | Untested | No matched naive three-bit baseline in the supplied notebooks | Do not claim until the matched study and ablations are complete. |
| The complete model is INT8 or three-bit | False | Only the fusion activation is fake-quantized | “INT8-like or three-bit-style fusion bottleneck.” |
| The checkpoint is compressed by 4×–10× | False in current artifacts | Checkpoints retain floating-point tensors | Do not claim until a packed export is measured. |
| Held-out three-bit accuracy is approximately 95% | Invalid | The relevant cell evaluates the full cleaned cohort | Exclude from all public claims. |
| The model uses 44 meaningful metadata variables | False | Only normalized age is active | “Image–age fusion.” |
| The system is clinically validated | False | Retrospective research experiment only | “Research-only classifier experiment.” |
| Compression harms uncommon classes earlier | Descriptively supported, inferentially untested | Macro-F1 and rare recall decline while AUC remains high | “Observed results are consistent with earlier class-balanced degradation.” |
| A future class-reliability-aware adaptive quantizer is novel | Unknown | Proposed only; related class-based and mixed-precision methods exist | “A future research hypothesis requiring systematic comparison.” |

## Safe research summary

> This repository provides a reproducible framework for patient-isolated precision stress testing of an image–age fusion representation. Preliminary phase-specific results suggest that moderate precision reduction is more tolerable than aggressive three-bit-style approximation, but matched experiments are required before comparative conclusions.

## Safe engineering summary

> Refactored five medical-ML notebooks into a tested PyTorch package with grouped manifests, leakage assertions, reusable quantizers, statistical reports, provenance-aware checkpoints, CI, and an explicit evidence audit.
