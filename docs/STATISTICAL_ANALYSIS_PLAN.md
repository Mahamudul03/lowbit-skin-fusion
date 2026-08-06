# Statistical Analysis Plan

## Primary outcome

Macro-F1 on the frozen patient-isolated test set.

## Primary comparison

For one preselected backbone, compare transform-residual condition with naive symmetric 3-bit bottleneck quantization. FP32, FP16, and INT8-like conditions provide context.

## Unit of resampling

Patient, not image. All images belonging to a sampled patient remain together in each bootstrap resample.

## Repetition

Train each condition with at least three seeds. Report every seed. Summaries should include mean, standard deviation, median, and range across seeds.

## Confidence intervals

For each seed, compute 95% patient-bootstrap intervals for macro-F1 and accuracy. For the paired method comparison, use identical bootstrap patient samples and report the interval for the metric difference.

## Rare classes

Report support and recall for every class. Do not interpret a perfect score from a class with one or very few examples as stable evidence.

## Missing classes in resamples

Use the full fixed label set when calculating macro-F1 so absent classes receive zero contribution rather than silently changing the estimand. Report the number of successful bootstrap resamples.

## Secondary outcomes

AUC, calibration, weighted F1, latency, memory, and size are secondary. Avoid selecting a winning method by whichever secondary metric happens to be favorable.

## Multiple backbones

Treat additional backbones as replication or interaction analyses. Pre-specify whether the study is testing an average quantizer effect, a backbone-specific effect, or both.

## Decision rule

Choose any non-inferiority margin or practical-acceptability threshold before final test evaluation and justify it from clinical or deployment requirements. Do not infer a threshold after viewing the results.
