# Research and Scholarship Brief

## Research identity

> I study statistically reliable and resource-efficient multimodal machine learning, with particular interest in identifying when compression begins to harm underrepresented groups.

This repository is evidence of a developing research program rather than a single accuracy result. It shows problem formulation, model implementation, statistical reasoning, evidence auditing, reproducibility, and the ability to revise an initial idea after discovering prior art and experimental limitations.

## Problem statement

Low-precision computation can reduce the cost of machine-learning systems, but top-line metrics may conceal unequal degradation. In imbalanced medical classification, uncommon classes may lose recall before aggregate accuracy or AUC appears unacceptable. The project therefore studies precision reduction at the shared image–age fusion bottleneck using patient-isolated and minority-class-sensitive evaluation.

## Central research question

> At what precision does a multimodal fusion representation cease to preserve acceptable class-balanced performance?

## Defensible research gap

Image–metadata fusion has been studied in dermatology, and low-bit quantization has been studied for weights, activations, transformers, vector representations, and rotated spaces. However, the intersection—controlled precision stress testing of a compact multimodal medical fusion representation with patient isolation, leakage auditing, and minority-class reliability—appears less systematically characterized in the literature reviewed to date.

This is a **candidate gap**, not a claim that no related work exists. A publication must document a systematic search and compare directly with class-based, mixed-precision, rotation-based, residual, and reliability-oriented quantization methods.

## Present contribution

- Formulated a reliability-centered precision ladder for image–age fusion.
- Built a reusable PyTorch research framework across five visual backbones.
- Implemented identity, symmetric INT8-like, naive three-bit, and transform-residual fake quantizers.
- Designed patient-grouped splitting, train-only preprocessing, leakage assertions, and patient-level bootstrap evaluation.
- Audited five notebooks and excluded an invalid full-cohort evaluation rather than using an attractive but misleading result.
- Converted exploratory notebooks into tested, configuration-driven research software.

## What this demonstrates to a supervisor

1. **Research judgment:** distinguishes novelty from prior art and evidence from aspiration.
2. **Statistical maturity:** prioritizes class balance, grouping, uncertainty, and comparable experimental design.
3. **Technical independence:** develops models, quantizers, training pipelines, tests, and audits.
4. **Integrity:** documents contradictory results and invalid evaluations openly.
5. **Research potential:** identifies a focused next method rather than overstating the current prototype.

## Future research agenda

### Study 1 — Controlled precision stress test

A matched FP32/FP16/INT8/three-bit comparison on one patient manifest with repeated seeds, calibration, confidence intervals, ablations, and hardware measurements.

### Study 2 — Class-reliability-aware adaptive bit allocation

A constrained mixed-precision method that learns where precision is most valuable while penalizing class-specific decision-margin loss and maintaining a target average bit budget. This direction is proposed only; it must be differentiated from class-based quantization and other adaptive precision methods.

### Study 3 — External and subgroup validation

Test whether the precision–reliability relationship transfers across institutions, acquisition devices, skin tones, demographic groups, and disease distributions.

## Suggested use in applications

- Put the repository in the **Research Experience** section of the CV, not only under Projects.
- Link directly to this brief and the one-page summary rather than expecting reviewers to explore every file.
- In the statement of purpose, emphasize the research question, the audit, and the next hypothesis.
- Tailor each application to faculty working in trustworthy ML, medical imaging, efficient AI, multimodal learning, statistical learning, or edge inference.
- Do not describe the work as clinically validated, fully quantized, or publication-proven.

## Thirty-second scholarship pitch

> I developed a patient-isolated image–age learning framework to study when low-precision representations begin to damage minority-class performance. The first experiments showed that aggregate AUC can remain high even as macro-F1 declines, so I rebuilt the work as a reproducible precision-stress-testing platform with leakage checks, statistical uncertainty, and explicit evidence auditing. My next goal is to develop adaptive precision allocation that protects class-specific decision margins under a resource budget.
