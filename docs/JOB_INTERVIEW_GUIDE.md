# Job Interview Guide

## Sixty-second project explanation

> I took five exploratory medical-ML notebooks and rebuilt them as a reproducible precision-testing system. The model fuses a skin image with age in a 256-dimensional bottleneck, then compares full, mixed, INT8-like, and three-bit-style representations. The key finding was methodological: the original phases were not directly comparable, and one attractive result evaluated the full cohort. I created immutable patient manifests, leakage checks, reusable quantizers, tests, CI, checkpoint provenance, statistical reports, and an evidence registry so future comparisons are auditable. The project demonstrates both ML research and production-oriented engineering judgment.

## Technical depth questions

### Why patient grouping?

Images from one patient can be correlated. Random image-level splitting can leak patient-specific signals into the test set and overestimate generalization.

### Why macro-F1?

Accuracy and weighted metrics are dominated by common classes. Macro-F1 gives each class equal weight and is more sensitive to rare-class failures.

### Why can AUC remain high while macro-F1 falls?

AUC measures ranking across thresholds; macro-F1 depends on final class decisions at the chosen decision rule. A quantized representation may preserve relative score ordering while shifting boundaries or calibration enough to increase mistakes.

### Is this a real three-bit model?

Not yet. The current operator simulates a conceptual low-bit fusion representation but reconstructs floating-point activations and stores floating-point weights. Real compression requires packed formats and hardware kernels.

### What would you productionize next?

- deterministic data/version management;
- experiment tracking and artifact storage;
- containers and reproducible environments;
- packed export and hardware profiling;
- serving and monitoring;
- subgroup, drift, privacy, and safety controls.

## Behavioral story

**Situation:** Early notebook phases appeared to show strong low-bit results.  
**Task:** Determine whether the evidence supported a public research claim.  
**Action:** Traced each metric to its cell and cohort, found inconsistent test sets and one full-cohort evaluation, excluded the invalid result, and built a claims registry plus reproducible matched protocol.  
**Result:** Produced a repository that is less sensational but substantially more credible, testable, and useful for future research.

## What not to say

Do not claim clinical deployment, algorithmic originality, packed compression, or direct FP32-versus-FP16 improvement until those claims are supported by matched experiments.
