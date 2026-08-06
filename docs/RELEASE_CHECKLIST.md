# Release Checklist

## Identity and links

- [ ] replace every `REPLACE_ME` placeholder;
- [ ] verify both author names and add valid ORCID identifiers in `CITATION.cff`;
- [ ] update repository URLs in `pyproject.toml`;
- [ ] add contact method without exposing private information.

## Data and privacy

- [ ] verify dataset license and citation;
- [ ] confirm no images, raw metadata, patient identifiers, manifests, or local paths are tracked;
- [ ] inspect all notebook outputs and figures for identifiable content;
- [ ] document data access rather than redistributing restricted files.

## Evidence

- [ ] run `python scripts/audit_repository.py`;
- [ ] run `pytest` and `ruff check src tests scripts`;
- [ ] verify every README number exists in the audited CSV;
- [ ] exclude invalid full-cohort and unverified benchmark figures;
- [ ] label unmatched historical results as phase-specific.

## Reproducibility

- [ ] freeze one manifest and record SHA-256;
- [ ] capture package versions and hardware;
- [ ] tag release `v0.2.0` or later;
- [ ] attach machine-readable reports, not private checkpoints, where licensing permits;
- [ ] include a changelog entry.

## Communication

- [ ] retain the research-only disclaimer;
- [ ] avoid “clinical,” “deployment-ready,” “fully quantized,” and superiority claims;
- [ ] explain that the transform-residual condition is TurboQuant-inspired, experimental, and fake-quantized;
- [ ] identify the naive 3-bit matched comparison as pending until completed.
