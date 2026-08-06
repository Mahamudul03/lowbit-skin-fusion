# Results and Evidence Rules

## Primary file

`audited_notebook_results.csv` contains values directly visible in phase-specific notebook outputs. Each row records the source notebook, cell index, test size, quantization scope, and evidence status.

## Comparability

Rows may be compared **within** a `comparability_group` only. The current historical groups use different test cohorts across FP32, FP16, INT8, and historical transform-residual phases. They are descriptive evidence, not a causal precision ladder.

## Exclusions

`excluded_or_unverified_results.csv` preserves conflicting figures so they cannot be accidentally rediscovered and promoted. It includes:

- the invalid ~95% three-bit full-cohort evaluation;
- the unverified 17-checkpoint evaluator output;
- a hard-coded plotting table with different values.

## Precision

Some classification reports display only two decimal places. Exact percentages were computed from displayed confusion-matrix counts where possible. Macro-F1 values use the more precise notebook summaries when present.

## Required replacement

Once matched experiments are run, write one JSON report per seed and build a new table from those reports. Do not overwrite the historical audit; add a versioned `matched_experiments_v1.csv` with manifest and commit hashes.
