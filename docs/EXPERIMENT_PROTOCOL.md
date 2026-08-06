# Publication-Grade Experiment Protocol

## Primary estimand

For each backbone, estimate the paired change in test macro-F1 between FP32 and each precision condition on the same patient-isolated test manifest.

\[
\Delta_{b} = F1_{macro}(Q_b) - F1_{macro}(FP32)
\]

A non-inferiority margin must be selected and justified **before** evaluating the final test set. This repository does not prescribe a clinical acceptability threshold.

## Fixed elements

The following must remain identical across conditions:

- split manifest and image inclusion list;
- train-only age imputation and scaler parameters;
- label mapping;
- image preprocessing and augmentation;
- pretrained initialization policy;
- optimizer, learning-rate schedule, epochs, and weight decay;
- class weighting and loss;
- checkpoint selection criterion;
- calibration method;
- test-time preprocessing;
- hardware and benchmarking procedure.

Only the declared precision intervention may differ.

## Precision conditions

1. **FP32:** identity bottleneck, no autocast.
2. **FP16 AMP:** identity bottleneck with CUDA automatic mixed precision.
3. **INT8-like:** symmetric 8-bit fake quantization of the 256-D bottleneck.
4. **Naive 3-bit:** symmetric 3-bit fake quantization of the same bottleneck.
5. **transform-residual condition:** transform-centroid-residual 3-bit-style fake quantization.

Optional deployment experiments must be reported separately from these representation-robustness experiments.

## transform-residual condition ablations

At minimum:

- naive uniform/symmetric 3-bit quantization;
- four-centroid quantization without residual recovery;
- residual sign recovery without the first transform;
- transformed centroid quantization without residual sign;
- full transform-residual condition;
- alternative residual scale formulations, clearly versioned.

## Backbones

Begin with one resource-efficient backbone—MobileNetV3-Large or EfficientNet-B0—to complete the controlled method study. Expand to ResNet-50, DenseNet-121, and ViT-B/16 only after the pipeline is stable.

## Repetitions

Run at least three independent seeds per condition. Five is preferable when compute permits. Report the seed-level distribution rather than only the best run.

## Metrics

### Primary

- macro-F1;
- per-class recall for each disease.

### Secondary

- accuracy;
- weighted F1;
- macro recall;
- one-vs-rest macro AUC;
- negative log-likelihood;
- Brier score;
- expected calibration error;
- confusion matrix.

### Efficiency

- peak accelerator memory during training and inference;
- images per second and latency with confidence intervals;
- parameter count;
- serialized floating-point checkpoint size;
- packed artifact size, only when an actual packer/exporter exists;
- optional energy measurement with a documented tool.

## Uncertainty

Compute patient-level bootstrap confidence intervals, resampling patients with replacement and retaining all images from each sampled patient. For repeated seeds, report both seed variability and patient-bootstrap uncertainty.

## Multiple comparisons

Pre-specify the primary backbone and primary pairwise comparisons. Treat additional backbones and metrics as secondary or exploratory. Adjust inferential claims when many comparisons are tested.

## Calibration

Fit any temperature scaling or class-wise calibration only on validation predictions. Freeze the calibrator before final test evaluation. Report uncalibrated and calibrated metrics separately.

## Checkpoint lineage

Every checkpoint bundle must contain:

- model state;
- optimizer state;
- epoch and best validation macro-F1;
- full configuration;
- label map;
- split-manifest SHA-256;
- code commit hash;
- library and hardware report;
- random seed;
- scaler parameters;
- quantizer version.

## Test-set governance

The final test set should be evaluated once per frozen model family after all choices are fixed. Iterative development should use training/validation or grouped cross-validation. External validation is required before any general clinical claim.
