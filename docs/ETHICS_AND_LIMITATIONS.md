# Ethics, Safety, and Limitations

## Medical safety boundary

This repository is an engineering and machine-learning research artifact. It has not undergone clinical validation, prospective testing, regulatory review, human-factors evaluation, or deployment monitoring. It must not be used for diagnosis or treatment.

## Fairness and subgroup reliability

Class imbalance is only one dimension of fairness. A publication-grade study should assess performance across relevant demographic and acquisition subgroups, subject to lawful and ethical data access. Skin-image systems are especially vulnerable to domain shift caused by skin tone, lighting, camera, site, and annotation practice.

## Patient leakage

Patient-grouped splitting reduces one important leakage risk, but it does not exclude duplicate images, family/site correlations, preprocessing leakage, or temporal leakage. Near-duplicate detection and source-level audits are still required.

## Privacy

Do not commit images, raw metadata, patient identifiers, or local manifests. Inspect notebook outputs and plots for filenames or identifiable content before publication.

## Uncertainty and rare classes

Rare-class metrics from one or a few test examples are not stable. Report support, confidence intervals, and failure cases. Never imply reliability from an isolated perfect class score.

## Environmental claims

Lower numerical precision can reduce resource use on suitable hardware, but fake quantization alone does not establish energy savings. Measure actual kernels and devices before making environmental or cost claims.

## Novelty claims

transform-residual condition is a candidate contribution. Novelty and superiority require a current literature review, matched baselines, ablations, statistical evidence, and clear differentiation from transform-domain, residual, sign, and Hadamard-based quantization methods.
