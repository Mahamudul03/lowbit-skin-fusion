# Repository Map

## `src/lowbit_skin_fusion`

- `quantization.py`: identity, symmetric fake quantization, and transform-residual condition.
- `models.py`: interchangeable torchvision backbones and image-age fusion model.
- `data.py`: image indexing, patient-grouped splitting, leakage assertions, and train-only age scaling.
- `datasets.py`: manifest-driven PyTorch dataset and transforms.
- `losses.py`: logit-adjusted focal loss used in the notebooks.
- `metrics.py`: class-balanced metrics and patient-level bootstrap intervals.
- `engine.py`: training, prediction, evaluation, and checkpoint helpers.
- `reproducibility.py`: deterministic seed and environment report.

## `configs`

Human-readable YAML configurations. The naive 3-bit and transform-residual condition files are designed for the required matched baseline.

## `scripts`

- `prepare_manifest.py`: creates one immutable patient split and training-only age scaler.
- `train.py`: trains one configuration and writes a checkpoint plus JSON report.
- `quantizer_smoke_test.py`: validates synthetic forward/backward behavior.
- `audit_repository.py`: checks public notebook hygiene, result schema, placeholders, and forbidden claims.

## `notebooks/legacy_public`

Sanitized, output-free copies of the original exploratory notebooks. They are historical records, not the canonical training pipeline. Use scripts and package code for new experiments.

## `results`

- `audited_notebook_results.csv`: defensible phase-specific metrics with evidence status.
- `excluded_or_unverified_results.csv`: conflicting or invalid comparisons.
- `README.md`: interpretation rules.

## `docs`

Research framing, scholarship brief, engineering case study, gap matrix, audit, protocol, claims registry, data/model cards, ethics, roadmap, and release guidance. `docs/index.md` can be used as a GitHub Pages landing page.

## `portfolio`

Reusable templates for a GitHub profile README, LinkedIn project entry, and short project summaries. These templates must be completed with real links and contact details before publication.
