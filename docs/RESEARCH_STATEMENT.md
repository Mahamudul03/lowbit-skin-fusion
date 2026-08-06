# Research Statement

## Working title

**Reliability Under Low Precision: Patient-Isolated Evaluation of Quantized Image–Age Fusion**

## Research identity

This project studies reliable and resource-efficient multimodal learning, with emphasis on identifying when compression begins to harm uncommon classes.

## Central question

> How far can the numerical precision of a 256-dimensional image–age fusion representation be reduced before patient-isolated, class-balanced performance becomes unacceptable?

## Motivation

Three problems interact: class imbalance can hide rare-class failure; modern visual backbones can be costly; and compression may preserve aggregate ranking while damaging calibrated class decisions. The study therefore treats macro-F1, per-class recall, uncertainty, and leakage as primary concerns.

## Formalization

Let image features be \(v=f_\theta(x)\), age features be \(a=g_\phi(m)\), and the fusion bottleneck be

\[
z=P([v;a]), \qquad z\in\mathbb{R}^{256}.
\]

The classifier receives \(Q_b(z)\), where \(Q_b\) is identity, an FP16 computation path, INT8-like fake quantization, naive three-bit fake quantization, or a TurboQuant-inspired transform-residual condition.

## Research questions

1. How do visual backbones perform under one patient-isolated protocol?
2. Is FP16 non-inferior to FP32 on macro-F1?
3. How robust is the fusion representation to INT8-like discretization?
4. Does the transform-residual condition outperform ordinary three-bit quantization?
5. Do uncommon classes deteriorate earlier than aggregate metrics suggest?
6. Which precision–backbone combination gives the strongest reliability–efficiency trade-off?
7. Can adaptive bit allocation preserve class-specific margins under a constrained average bit budget?

## Present hypotheses

- FP16 will be non-inferior to FP32 under matched evaluation.
- INT8-like bottleneck quantization will cause limited macro-F1 degradation.
- Aggressive three-bit approximation will damage macro-F1 before AUC.
- A transform-residual condition may outperform naive three-bit quantization, but this remains untested.

## Current contribution

The current contribution is experimental and methodological: a reproducible framework for patient-isolated, class-balanced precision stress testing, plus an evidence audit and a controlled next-study protocol. It does not claim invention of the underlying rotation or residual-sign components.

## Future contribution

A stronger second-stage study will investigate class-reliability-aware adaptive precision. This is a proposed research direction, not an implemented or proven method.
