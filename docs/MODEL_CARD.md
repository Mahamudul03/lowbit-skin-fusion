# Model Card

## Model family

A pretrained visual backbone and an age MLP are concatenated, projected to a 256-dimensional fusion bottleneck, optionally fake-quantized, and classified into six skin-disease categories.

## Supported backbones

- EfficientNet-B0
- ResNet-50
- DenseNet-121
- MobileNetV3-Large
- ViT-B/16

## Inputs

- RGB clinical image resized to 224 × 224 and normalized with ImageNet statistics;
- one standardized age value.

## Outputs

Six logits and the 256-dimensional post-quantizer fusion representation.

## Precision modes

| Mode | Mechanism | Deployment meaning |
|---|---|---|
| FP32 | identity bottleneck | full-precision reference |
| FP16 AMP | CUDA autocast, identity bottleneck | mixed computation; checkpoint not necessarily smaller |
| INT8-like | per-sample symmetric fake quantizer | bottleneck robustness study, not full INT8 model |
| Naive 3-bit | per-sample symmetric fake quantizer | controlled low-bit baseline |
| transform-residual condition | transform-centroid-residual fake quantizer | experimental 3-bit-style representation |

## Training objective

The supplied notebooks use class-weighted focal loss with prior logit adjustment. This can improve attention to underrepresented classes but also introduces hyperparameters requiring consistent validation.

## Evaluation priorities

Macro-F1 and class-specific recall are primary. Accuracy, weighted F1, and AUC are insufficient alone under imbalance.

## Limitations

- no independent rerun in the generated repository archive;
- unmatched historical precision cohorts;
- no external validation;
- small minority-class support;
- no packed low-bit export;
- no verified clinical calibration or decision threshold;
- age is the only active metadata variable;
- pretrained backbones may carry source-domain biases;
- no robustness study across devices, skin tones, sites, or acquisition protocols.

## Ethical use

Research only. Predictions must not be presented to patients or clinicians as validated medical advice.
