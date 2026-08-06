# Paper Outline

## Recommended first-paper title

**Reliability Under Low Precision: Patient-Isolated Evaluation of Quantized Image–Age Fusion for Imbalanced Skin Disease Classification**

Avoid a method name in the title unless a genuinely differentiated method has been implemented and validated against current baselines.

## Abstract structure

1. resource constraint and class-imbalance problem;
2. image–age fusion bottleneck and patient-isolated design;
3. matched precision conditions;
4. primary macro-F1 and class-specific estimands;
5. uncertainty, calibration, and systems measurements;
6. main finding and limitation;
7. conclusion about the reliability–precision boundary.

## Main sections

1. Introduction
2. Related Work and Novelty Boundary
3. Dataset, Ethics, and Patient-Level Protocol
4. Image–Age Fusion Architecture
5. Precision Conditions
6. Experimental Design and Statistical Analysis
7. Primary Results
8. Class-Specific Reliability and Calibration
9. Ablations and Representation Distortion
10. Systems Evaluation
11. Discussion and Limitations
12. Conclusion

## Core figures

- architecture and quantization point;
- patient split and evidence workflow;
- macro-F1 versus precision with intervals;
- per-class recall degradation;
- calibration and confidence changes;
- representation distortion;
- fixed-hardware performance–memory Pareto plot;
- transform-residual ablations.

## Core tables

- dataset and patient supports;
- matched results by seed;
- paired differences and confidence intervals;
- per-class metrics;
- ablations;
- systems measurements;
- comparison with prior work using equivalent claim boundaries.
