# Changelog

All notable changes follow a versioned research-release workflow.

## [0.2.0] — 2026-08-06

### Changed

- repositioned the project as reliability-focused precision stress testing rather than a new three-bit primitive;
- renamed the supported public operator to `TransformResidual3BitQuantizer`, retaining the historical name as a compatibility alias;
- added verified prior-art boundaries for TurboQuant, QuaRot, SpinQuant, multimodal dermatology, and class-based quantization;
- replaced placeholder author metadata with Mahamudul Hasan and Md. Bipul Hossen;
- redesigned the README with separate scholarship/research, engineering/hiring, and reviewer paths.

### Added

- project one-pager;
- scholarship and research brief;
- engineering case study and interview guide;
- research program and gap matrix;
- literature-search log;
- authorship and CRediT guidance;
- CV, GitHub profile, LinkedIn, and professor-outreach templates;
- reporting, release, and portfolio-launch standards;
- GitHub Pages navigation page.

### Research caveats

- no dataset or checkpoints were supplied for independent reruns;
- historical precision phases use different held-out cohorts;
- low-bit methods remain fusion-bottleneck fake quantizers rather than packed whole-model deployments;
- the transform-residual condition requires matched baselines and ablations;
- the proposed class-reliability-aware adaptive quantizer is a future research direction, not an implemented or proven contribution.

## [0.1.0] — 2026-08-06

### Added

- reusable quantizers and multimodal models;
- patient-grouped split and train-only preprocessing utilities;
- manifest-driven training, tests, CI, sanitized notebooks, audited results, and research documentation.
