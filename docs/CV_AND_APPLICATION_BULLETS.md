# CV and Application Bullet Bank

Use only bullets that remain true at the time of application. Do not combine preliminary results from different patient cohorts into a comparative claim.

## Research-focused CV

- Developed a patient-grouped multimodal learning framework to study how FP16, INT8-like, and three-bit-style fusion representations affect macro-F1, calibration, and class-specific recall in imbalanced skin-disease classification.
- Designed a reproducible precision-stress-testing protocol with immutable split manifests, leakage assertions, repeated-seed evaluation, patient-level bootstrap confidence intervals, and predeclared claim boundaries.
- Audited five experimental notebooks, identified an invalid full-cohort evaluation, and built an evidence registry separating supported, unverified, and excluded findings.
- Implemented and documented a TurboQuant-inspired transform-residual bottleneck quantizer while explicitly distinguishing adaptation from algorithmic invention.

## ML engineering or data-science CV

- Refactored five research notebooks into a tested PyTorch package with configuration-driven experiments, reusable models and quantizers, CI, provenance-aware checkpoints, and machine-readable reports.
- Built a patient-isolated data pipeline with grouped split search, leakage checks, train-only preprocessing, manifest hashing, and reproducible experiment configuration.
- Implemented unit-tested fake-quantization modules and distortion diagnostics, including symmetric INT8/three-bit baselines and a transform-residual low-bit operator with straight-through gradients.
- Established quality gates for notebook sanitation, result-schema validation, evidence auditing, and release integrity.

## Scholarship statement sentence

> This project taught me that efficient machine learning is not only a compression problem: under class imbalance, a method can preserve aggregate discrimination while losing reliability for uncommon classes, which motivates my planned research on class-reliability-aware adaptive precision.

## LinkedIn or portfolio summary

> Built a reproducible PyTorch framework for patient-isolated precision stress testing of image–age fusion models. The project compares full, mixed, INT8-like, and three-bit-style fusion representations while tracking macro-F1, class-specific degradation, leakage, provenance, and the gap between fake quantization and actual deployment.

## Prohibited wording

Do not write:

- “invented the first three-bit skin-disease model”;
- “reduced storage by 8×” without a packed export measurement;
- “achieved 95% held-out three-bit accuracy”;
- “clinically validated diagnostic system”;
- “44 clinical metadata features” when only age is active;
- “FP16 outperformed FP32” when the historical cohorts differ.
