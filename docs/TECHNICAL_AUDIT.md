# Technical Audit of the Supplied Notebooks

**Audit date:** 2026-08-06  
**Scope:** five supplied Jupyter notebooks; no dataset or checkpoints were available for independent reruns.

## Audit status legend

- **Supported:** directly visible in a phase-specific held-out notebook output.
- **Needs rerun:** plausible but not traceable to one immutable manifest and checkpoint lineage.
- **Invalid for the stated claim:** evaluation procedure does not support the claim.

## High-confidence positive findings

1. The notebooks repeatedly use `StratifiedGroupKFold` with `Patient_id` as the grouping variable.
2. Several phases contain explicit assertions that train, validation, and test patients do not overlap.
3. Age imputation and `StandardScaler` fitting are generally performed on the training partition.
4. Macro-F1, per-class reports, confusion matrices, and multiclass one-vs-rest AUC are reported.
5. The 3-bit notebook saves model state, label mapping, and scaler information in checkpoint bundles.
6. The custom quantizer is differentiable through a straight-through estimator.

These are valuable research practices and form the foundation of the refactored package.

## Critical finding 1: precision phases do not share one test cohort

The notebooks report several different held-out sizes:

- FP32 evaluations: 178 test images;
- one FP16 branch: 184 test images;
- later FP16 evaluations: 158 test images;
- INT8 and phase-specific 3-bit evaluations: 163 test images.

The split-generation code is also redefined multiple times with different seed searches. As a result, a numerical difference such as “FP16 exceeded FP32 by X points” is not attributable to precision alone.

**Required correction:** create and version one immutable split manifest, then run every condition against that manifest.

## Critical finding 2: the ~95% three-bit comparison uses the full cohort

In `3-Bit TurboQ Link Quantization.ipynb`, cell 12 creates:

```python
df_test = df_clean.copy()
```

It then evaluates both 3-bit checkpoints over the complete cleaned dataset. This includes training and validation samples and is not a held-out test evaluation. The reported 95.05% and 95.23% accuracies are therefore **invalid as generalization results** and are excluded from the audited evidence table.

The phase-specific held-out outputs in cells 5 and 11—77.91% and 74.85% accuracy—are the defensible notebook results.

## Critical finding 3: the unified benchmark conflicts with phase outputs

`Comparative Benchmark & Trade-off Analysis.ipynb` invokes an external script, `evaluate_all_models.py`, that was not supplied. Its output reports approximately 98–99% accuracy for several FP32 checkpoints, while the original FP32 phase reports approximately 81–88% on 178 test images.

Because the evaluator, split manifest, preprocessing lineage, and checkpoint metadata are absent, the unified benchmark is classified as **needs rerun** and is not used as primary evidence.

A later plotting cell also contains a hard-coded data table that differs from the preceding evaluator output. Those figures are presentation drafts, not auditable experimental evidence.

## Major finding 4: quantization scope is narrower than checkpoint labels suggest

The INT8-like and 3-bit-style code modifies the 256-dimensional fused activation. The backbone, fusion layer weights, classifier weights, and checkpoint tensors remain floating point.

Consequences:

- checkpoint size remains close to FP32;
- the project does not yet demonstrate packed low-bit storage;
- latency measured through floating-point fake quantization does not establish real low-bit hardware speedup;
- “INT8 model” and “3-bit model” should be replaced by “INT8-like bottleneck” and “3-bit-style bottleneck” unless the scope is stated immediately.

## Major finding 5: FP16 AMP does not imply a half-size checkpoint

Automatic mixed precision changes selected computation dtypes during training/inference. Standard `state_dict` checkpoints generally retain floating-point parameters. A size reduction claim requires explicit conversion/export and verification.

## Major finding 6: the active metadata is age only

The notebooks allocate a 44-element metadata vector but set only element zero to scaled age. The remaining 43 elements are zero. The accurate description is **image-age fusion**, not broad clinical-metadata fusion.

The refactored code defaults to `metadata_dim: 1`. A 44-dimensional setting can be used only for exact legacy reproduction.

## Major finding 7: post-hoc calibration is inconsistent

Some FP16 branches tune per-class probability multipliers on validation data, while later branches use direct predictions. This creates an additional intervention beyond precision and complicates comparisons.

**Required correction:** define one calibration method prospectively, fit it only on validation data, and report calibrated and uncalibrated results separately.

## Major finding 8: rare-class support is very small

The FP16 test cohort used by several models contains only one Atopic Dermatitis image. The INT8/3-bit cohort contains seven. A class F1 based on one image is extremely unstable.

**Required correction:** report patient-level bootstrap confidence intervals, class supports, and—if possible—repeated grouped cross-validation or an external cohort.

## Major finding 9: absolute paths and repeated definitions reduce reproducibility

The notebooks contain local Windows paths, repeated model classes, repeated split functions, and mutable global state. Executing cells out of order can change the active split, loader, architecture, or checkpoint target.

**Correction in this repository:** paths are parameterized, notebooks are sanitized, reusable logic is packaged, and training is manifest-driven.

## Major finding 10: latency and storage claims are exploratory

Existing latency values lack a complete protocol describing warm-up, synchronization, batch size, repetitions, device, software versions, precision kernels, and uncertainty. Fake quantization can even add floating-point overhead.

**Required correction:** use a fixed benchmark harness and report median, interquartile range, device, power mode, batch size, warm-up, synchronization, and packed artifact size.

## Reproducibility priority list

1. Freeze one patient-level manifest and hash it.
2. Run matched FP32, FP16, INT8-like, naive three-bit, and transform-residual experiments.
3. Record three or more seeds per condition.
4. Save complete checkpoint bundles and machine-readable reports.
5. Add patient-level bootstrap confidence intervals.
6. Add transform-residual component ablations.
7. Separate fake-quantization science from packed-deployment engineering.
8. Preserve an untouched final test set or external validation cohort.

## Bottom line

The notebooks contain a credible research idea and several promising phase-specific results, but they do not yet support a causal cross-precision ranking or a deployment claim. The redesigned repository preserves the useful evidence while making the gaps explicit and executable.
