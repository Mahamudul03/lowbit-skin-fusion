# Precision Stress Testing of Image–Age Fusion Bottlenecks for Skin Disease Classification

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.2%2B-ee4c2c.svg)](https://pytorch.org/)
[![Tests](https://img.shields.io/badge/tests-12%20passing-brightgreen.svg)](tests/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Status: Research Alpha](https://img.shields.io/badge/status-research%20alpha-orange.svg)](docs/ROADMAP.md)

> **Research-only software.** This repository studies representation precision and reliability. It is not a medical device, does not provide diagnosis, and has not been clinically validated.

## Start here

| Visitor | Best first document | What it demonstrates |
|---|---|---|
| Professor, supervisor, or scholarship committee | [Research and Scholarship Brief](docs/SCHOLARSHIP_RESEARCH_BRIEF.md) | Research question, intellectual contribution, evidence, limitations, and future agenda |
| ML engineer, data scientist, or recruiter | [Engineering Case Study](docs/ENGINEERING_CASE_STUDY.md) | Software architecture, testing, reproducibility, trade-offs, and production thinking |
| Reviewer or research collaborator | [Experiment Protocol](docs/EXPERIMENT_PROTOCOL.md) | Matched comparisons, statistics, ablations, provenance, and reporting requirements |
| Anyone with two minutes | [Project One-Pager](docs/PROJECT_ONE_PAGER.md) | The complete project in one page |

## One-sentence project identity

> This project investigates how aggressively a compact image–age fusion representation can be quantized before patient-isolated, class-balanced performance becomes unreliable.

The work is best understood as a **reliability-focused precision stress test of a multimodal representation**, not as a claim to have invented three-bit quantization or built a clinically deployable classifier.

## Why this problem matters

Skin-disease datasets can be imbalanced, so overall accuracy can remain high while uncommon classes fail. At the same time, modern visual models can be expensive to train and deploy. Compression therefore creates a dual risk: it may reduce resource use while disproportionately damaging the classes with the least data.

This repository asks a stricter question than “does quantization work?”:

> **At what precision does the shared representation stop preserving acceptable performance for every class—not only the majority classes?**

## Model and precision ladder

```mermaid
flowchart LR
    I[Clinical image] --> V[Pretrained visual backbone]
    A[Normalized age] --> M[Age MLP]
    V --> F[256-D fusion bottleneck]
    M --> F
    F --> Q{Precision intervention}
    Q -->|FP32 / FP16| C[Six-class classifier]
    Q -->|INT8-like fake quantization| C
    Q -->|Naive 3-bit fake quantization| C
    Q -->|Transform-residual 3-bit-style fake quantization| C
```

Only the 256-dimensional fusion activation is fake-quantized in the low-bit conditions. The model weights and saved checkpoints remain floating point. Consequently, this repository does **not** yet demonstrate a fully packed INT8 or three-bit network, storage reduction, or hardware speedup.

## Contribution stack

### Demonstrated now

1. **Research framing:** quantization is evaluated as a class-balanced reliability problem rather than an accuracy-only compression problem.
2. **Evaluation design:** patient-grouped splitting, leakage assertions, macro-F1, per-class recall, calibration-ready reporting, and patient-level bootstrap utilities.
3. **Precision framework:** reusable FP32/FP16 controls, INT8-like and naive three-bit bottleneck fake quantizers, and a transform-residual low-bit condition.
4. **Evidence discipline:** historical notebook metrics are separated into supported, unverified, and excluded results with cell-level provenance.
5. **Engineering quality:** package structure, typed configuration, tests, CI, experiment manifests, checkpoint provenance, and release documentation.

### Proposed research direction—not yet implemented or claimed as novel

A future method will investigate **class-reliability-aware adaptive bit allocation**: learning where precision is most valuable while constraining the average bit budget and explicitly protecting minority-class decision margins. This direction must be compared with existing class-based, mixed-precision, fairness-aware, and reliability-oriented quantization work before any novelty claim is made.

## Novelty boundary

The historical notebook name “TurboQ-Link” is retained only for provenance. The reusable code calls the operator a **transform-residual three-bit-style quantizer** because its main ingredients have prior art:

- rotations and Hadamard transforms for quantization;
- centroid or scalar vector quantization;
- one-bit residual-sign correction;
- the two-stage construction described by TurboQuant.

The current scientific contribution is therefore the **application, controlled evaluation design, reliability analysis, and reproducible framework**. The project does not claim to invent Hadamard quantization, residual sign quantization, TurboQuant, or a new packed three-bit format. See [Related Work and Novelty](docs/RELATED_WORK_AND_NOVELTY.md) and [Research Gap Matrix](docs/RESEARCH_GAP_MATRIX.md).

## Audited historical evidence

These figures were read from phase-specific notebook outputs. Because the phases used different held-out cohorts, the rows are **not a controlled cross-precision leaderboard**.

| Condition | Backbone | Test images | Accuracy | Macro-F1 | AUC-ROC | Status |
|---|---:|---:|---:|---:|---:|---|
| FP32 | DenseNet-121 | 178 | 87.64% | 0.8500 | 0.9749 | Phase-specific held-out output |
| FP16 AMP | DenseNet-121 | 158 | 93.04% | 0.8694 | 0.9961 | Phase-specific; one class has support 1 |
| INT8-like bottleneck | EfficientNet-B0 | 163 | 87.73% | 0.8154 | 0.9848 | Phase-specific held-out output |
| Transform-residual 3-bit-style bottleneck | MobileNetV3-Large | 163 | 77.91% | 0.7205 | 0.9413 | Phase-specific held-out output |

The defensible interpretation is:

- moderate precision reduction appears more tolerable than aggressive three-bit-style approximation;
- INT8-like bottleneck discretization retains substantial information;
- high AUC can coexist with materially weaker macro-F1, indicating that ranking information may survive while balanced final decisions degrade;
- the existing results are preliminary until rerun on one immutable patient manifest.

A later approximately 95% three-bit table is excluded because that notebook cell evaluates the entire cleaned cohort rather than a held-out test set. Details are in the [Technical Audit](docs/TECHNICAL_AUDIT.md), [audited result table](results/audited_notebook_results.csv), and [exclusion ledger](results/excluded_or_unverified_results.csv).

## The decisive next experiment

Run FP32, FP16, INT8-like, naive three-bit, and transform-residual three-bit-style conditions using:

- one immutable patient-level manifest;
- the same backbone, initialization policy, augmentation, loss, training budget, and selection rule;
- at least three independent seeds;
- prospectively defined primary and non-inferiority criteria;
- patient-level confidence intervals and per-class analysis;
- transform-only, residual-only, centroid-only, and full-method ablations;
- fixed-hardware latency and memory measurements;
- a separate packed-export study before deployment claims.

The most important comparison is:

> **Transform-residual quantization versus ordinary three-bit quantization on the identical model and identical patients.**

## Repository map

```text
lowbit-skin-fusion/
├── src/lowbit_skin_fusion/   # reusable models, quantizers, data, metrics, engine
├── configs/                  # matched experiment definitions
├── scripts/                  # manifests, training, aggregation, auditing, smoke tests
├── tests/                    # unit tests
├── notebooks/legacy_public/  # sanitized research history; not the production API
├── results/                  # audited evidence and exclusion ledger
├── docs/                     # research, scholarship, hiring, ethics, and publication paths
├── portfolio/                # profile, CV, and public-communication templates
├── provenance/               # source hashes and validation records
├── data/                     # local manifest contract; dataset not redistributed
└── artifacts/                # ignored checkpoints and generated reports
```

## Quick start

```bash
git clone https://github.com/REPLACE_ME/lowbit-skin-fusion.git
cd lowbit-skin-fusion
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
python scripts/quantizer_smoke_test.py
python scripts/audit_repository.py
```

Create a patient-isolated manifest:

```bash
python scripts/prepare_manifest.py \
  --metadata /path/to/SkinDisNet_Metadata.csv \
  --image-root /path/to/images \
  --output data/split_manifest.csv \
  --summary data/split_summary.json \
  --min-test-per-class 5
```

Run matched conditions using the same manifest:

```bash
python scripts/train.py --config configs/fp32_efficientnet_b0.yaml --manifest data/split_manifest.csv
python scripts/train.py --config configs/int8_efficientnet_b0.yaml --manifest data/split_manifest.csv
python scripts/train.py --config configs/naive3_mobilenet_v3_large.yaml --manifest data/split_manifest.csv
python scripts/train.py --config configs/transform_residual3_mobilenet_v3_large.yaml --manifest data/split_manifest.csv
```

## Authors and affiliation

**Mahamudul Hasan** and **Md. Bipul Hossen**  
Department of Statistics, Begum Rokeya University, Rangpur, Bangladesh

The agreed CRediT statement and authorship safeguards are in [Authorship and Contributions](docs/AUTHORSHIP_AND_CONTRIBUTIONS.md).

## Citation and archival release

Use [CITATION.cff](CITATION.cff) for versioned software citation. Before a public archival release, complete the repository URL, ORCID identifiers, corresponding-author information, dataset license, and institutional review requirements. A public GitHub release can then be archived with Zenodo to create a DOI.

## License

The code is under the [MIT License](LICENSE). Dataset files, images, third-party checkpoints, pretrained weights, and external assets are not covered by this license.
