# Reporting and Release Standards

## Repository standards

The root repository should contain a clear README, license, citation metadata, contribution guidance, code of conduct, security policy, tests, automated dependency monitoring, code scanning, and release history. The profile should pin a small number of strongest projects and link directly to the relevant case study rather than relying on contribution counts alone.

## Research identity

- Create and maintain ORCID identifiers for both authors.
- Use consistent author names and affiliations across GitHub, ORCID, CVs, manuscripts, and archives.
- Agree CRediT roles before submission and verify every role.
- Add repository and archival DOI details only after they exist.

## Medical-AI reporting

A manuscript should map its reporting to:

- **CLAIM 2024** for AI in medical imaging;
- **TRIPOD+AI** when developing or evaluating a clinical prediction model;
- **STARD-AI** if the paper is framed as a diagnostic-accuracy study;
- the target journal’s data, code, ethics, and conflict-of-interest requirements.

## Reproducibility package

A release should include:

- immutable split-manifest hash;
- configurations and random seeds;
- environment and dependency information;
- training and model-selection policy;
- complete metrics, per-class results, and uncertainty intervals;
- ablation definitions;
- hardware and profiling protocol;
- code commit and checkpoint lineage;
- data-access and licensing instructions;
- known limitations and excluded analyses.

## Citation and archival release

1. Complete `CITATION.cff` and `.zenodo.json` with valid author identifiers and repository metadata.
2. Publish a versioned GitHub release only after the release checklist passes.
3. Connect the public repository to Zenodo and archive the release to obtain a DOI.
4. Cite the specific release in manuscripts, CVs, and applications.
5. Preserve a concept DOI for the project and version-specific DOI for exact reproducibility where supported.

## Visibility strategy

For a private repository, share access selectively with supervisors or collaborators. A private timestamp is useful internally but is not equivalent to public scholarly disclosure. Before making the project public, review dataset terms, institutional ownership, patent considerations, journal policy, privacy, and co-author agreement.
