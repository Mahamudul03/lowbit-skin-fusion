# Research Program

## Unifying theme

**Reliable efficiency for multimodal learning under class imbalance.**

The long-term goal is to understand and control how computational compression affects the least represented or most vulnerable classes, not merely the average prediction.

## Paper 1 — Controlled precision stress testing

### Working title

**Reliability Under Low Precision: Patient-Isolated Evaluation of Quantized Image–Age Fusion for Imbalanced Skin Disease Classification**

### Main contribution

A matched empirical study of how precision interventions at a compact multimodal fusion bottleneck affect aggregate, class-balanced, class-specific, and calibration performance.

### Minimum evidence

- one frozen patient-level split manifest;
- FP32, FP16, INT8-like, naive three-bit, and transform-residual three-bit-style conditions;
- at least three seeds, preferably more if computationally feasible;
- a prospectively declared primary endpoint such as macro-F1;
- uncertainty intervals and paired comparisons;
- per-class recall and calibration;
- ablations and representation-distortion analysis;
- fixed-hardware measurements;
- transparent limitations and reporting checklists.

### Novelty type

Primarily **experimental, methodological, and evaluative**, not a new quantization primitive.

## Paper 2 — Class-reliability-aware adaptive precision

### Working question

Can precision be allocated dynamically across fusion dimensions or samples while preserving minority-class decision margins under an average bit budget?

### Candidate formulation

For a full-precision teacher and a low-bit student, optimize:

\[
\mathcal{L} =
\mathcal{L}_{\text{balanced}}
+ \lambda_1 \mathcal{L}_{\text{distill}}
+ \lambda_2 \mathcal{L}_{\text{representation}}
+ \lambda_3 \mathcal{L}_{\text{class-margin}}
+ \lambda_4 \mathcal{L}_{\text{bit-budget}}.
\]

Potential precision choices could include 2, 3, 4, and 8 bits by group, channel, or sample. A differentiable gate or constrained search would choose precision while respecting a target average budget.

### Required differentiation

Before claiming novelty, compare with:

- class-based quantization;
- automated and differentiable mixed-precision quantization;
- fairness- or worst-group-aware compression;
- sensitivity-aware bit allocation;
- distillation-based quantization;
- multimodal and medical-model compression.

### Success criterion

At the same average bit budget, improve the predeclared worst-class or macro-F1 degradation relative to uniform and class-based baselines without unacceptable calibration or systems overhead.

## Paper 3 — External reliability and deployment

### Question

Does the precision–reliability trade-off generalize across datasets, institutions, devices, skin tones, age distributions, and disease prevalence?

### Required additions

- external dataset or prospective cohort;
- harmonized labels and metadata;
- subgroup and distribution-shift analysis;
- packed deployment and real hardware;
- latency, peak memory, energy where measurable;
- calibration and abstention policy;
- clinical expert review and governance.

## Thesis or scholarship narrative

The project can support a broader graduate-research agenda:

1. measure when efficiency interventions create unequal predictive harm;
2. develop constrained methods that preserve worst-group reliability;
3. validate the methods under distribution shift and deployment constraints.

This narrative is stronger and more durable than centering the portfolio on a single named three-bit operator.
