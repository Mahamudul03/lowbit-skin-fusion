# Short Project Summaries

## 25 words

A reproducible study of when low-precision image–age fusion begins to harm patient-isolated and minority-class-sensitive skin-disease classification.

## 50 words

Developed a PyTorch framework to compare FP32, FP16, INT8-like, and three-bit-style fusion representations in imbalanced skin-disease classification. The project emphasizes patient grouping, macro-F1, per-class reliability, uncertainty, reproducibility, and evidence auditing rather than unsupported claims of complete low-bit deployment.

## 100 words

This project investigates how aggressively a compact image–age representation can be quantized before class-balanced performance becomes unreliable. Five exploratory notebooks were refactored into a reusable PyTorch package with patient-grouped manifests, train-only preprocessing, matched experiment configurations, low-bit fake quantizers, patient-bootstrap metrics, tests, CI, provenance, and a claims registry. An audit identified incomparable historical cohorts and excluded a misleading full-cohort three-bit result. The present contribution is a reliability-focused precision evaluation framework; future work will test adaptive precision allocation designed to protect class-specific decision margins under an average bit budget.
