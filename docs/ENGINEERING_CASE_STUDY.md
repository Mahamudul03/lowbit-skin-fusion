# Engineering Case Study

## Executive summary

This repository converts five exploratory research notebooks into a maintainable machine-learning system for controlled precision experiments. The engineering challenge was not merely to reproduce model code; it was to create an auditable path from raw metadata to patient-isolated manifests, configurable training, statistical reports, and versioned research claims.

## Problem constraints

- Medical images may be correlated within patients.
- Class frequencies are imbalanced.
- Precision conditions must be compared under identical data and training policies.
- Low-bit fake quantization must not be confused with packed deployment.
- Historical notebook outputs contain inconsistent cohorts and one invalid full-cohort evaluation.
- Dataset files and checkpoints cannot be distributed in the repository.

## Architecture

```text
metadata CSV + image root
        │
        ▼
prepare_manifest.py
  ├─ image matching
  ├─ grouped split search
  ├─ patient-overlap assertions
  └─ train-only age scaling
        │
        ▼
immutable local manifest + hash
        │
        ▼
YAML config ──> train.py ──> model / quantizer / engine
                              ├─ checkpoint with provenance
                              ├─ predictions and metrics
                              └─ patient-bootstrap report
        │
        ▼
aggregate_reports.py + evidence registry + release audit
```

## Key engineering decisions

### Package-first design

Reusable code lives in `src/lowbit_skin_fusion/`; notebooks are retained only as historical evidence. This separates exploration from the supported API.

### Manifest-driven reproducibility

All experiments consume the same immutable split manifest. Checkpoints and reports record the manifest hash, configuration, and source commit so a result can be traced to its exact data partition and code state.

### Explicit quantization scope

The API calls the methods `fake quantizers` and applies them only to the fusion activation. This prevents checkpoint size or hardware speed claims that the implementation does not support.

### Backward-compatible terminology cleanup

The historical `TurboQLink3BitQuantizer` name remains as an alias for notebook provenance, while new code uses `TransformResidual3BitQuantizer`. This preserves compatibility without implying algorithmic ownership.

### Statistical output as a first-class artifact

The evaluation layer supports macro and weighted metrics, per-class results, and patient-level bootstrap intervals. The report aggregator is designed to build tables from machine-readable outputs rather than manual transcription.

### Evidence governance

`CLAIMS_AND_EVIDENCE.md`, the audited CSV, and the exclusion ledger prevent preliminary or invalid notebook figures from silently becoming résumé or publication claims.

## Quality gates

- Unit tests for Hadamard construction, quantizer shape and gradients, split isolation, configuration, and metrics.
- CI for tests, linting, notebook hygiene, and audit scripts.
- Sanitized public notebooks with outputs removed and source SHA-256 hashes retained.
- YAML, JSON, CFF, and repository schema checks.
- Synthetic quantizer smoke test with finite-gradient and distortion diagnostics.

## Skills demonstrated

- Python and PyTorch package design
- computer vision and multimodal modeling
- quantization-aware experimentation
- statistical evaluation under class imbalance
- data leakage prevention
- configuration and experiment management
- unit testing and CI
- documentation and software release practices
- research integrity and technical communication

## Remaining production work

The repository is research-grade, not production deployment software. A production path would require:

- packed integer representation and kernels;
- hardware-specific export and benchmarking;
- model serving API and input validation;
- monitoring for drift, subgroup degradation, calibration, and failures;
- privacy, security, and medical-device governance;
- external clinical validation.

## Interview narrative

> The hardest part was not implementing a quantizer. It was discovering that the original phases were not directly comparable and that a high three-bit result came from evaluating the full cohort. I treated that as an engineering and research-integrity problem: I created a claims registry, immutable split manifests, testable quantizer modules, provenance in checkpoints, and an exclusion ledger. The result is a system where attractive numbers cannot bypass the evidence pipeline.

## Suggested technical interview topics

- Why patient grouping is different from random image splitting.
- Why macro-F1 may be more sensitive than accuracy or AUC.
- Fake quantization versus packed integer deployment.
- Straight-through estimators and their limitations.
- Reproducible experiment manifests and checkpoint lineage.
- How to design matched ablations and non-inferiority criteria.
- How the pipeline would be adapted for MLflow, DVC, containerization, or cloud training.
