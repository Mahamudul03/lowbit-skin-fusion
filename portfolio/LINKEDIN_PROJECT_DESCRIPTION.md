# LinkedIn Project Description

Built a reproducible PyTorch framework for precision stress testing of image–age fusion models in imbalanced skin-disease classification. The system compares FP32, FP16, INT8-like, naive three-bit, and transform-residual bottleneck representations under patient-grouped evaluation.

Key work includes reusable model and quantizer modules, leakage-resistant split manifests, train-only preprocessing, macro and class-specific metrics, patient-level bootstrap intervals, CI, notebook sanitation, checkpoint provenance, and an evidence registry that excludes invalid or incomparable results.

The project is research-only. Its current contribution is an evaluation and reproducibility framework; it does not claim a fully packed three-bit network or clinical validation.
