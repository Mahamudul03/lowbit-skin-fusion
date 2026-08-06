# Portfolio Launch Checklist

## Identity

- [ ] Confirm the final author names and order with both authors.
- [ ] Add both ORCID identifiers.
- [ ] Add a professional GitHub profile photo, concise bio, university affiliation, and contact link.
- [ ] Create a GitHub profile README and pin three to five relevant repositories.

## Repository metadata

- [ ] Replace every `REPLACE_ME` repository URL.
- [ ] Add topics: `quantization`, `medical-imaging`, `multimodal-learning`, `pytorch`, `reproducible-research`, `class-imbalance`.
- [ ] Add a concise repository description.
- [ ] Configure the social preview image.
- [ ] Confirm the code license and dataset license are legally compatible.
- [ ] Enable Dependabot alerts and review automated dependency pull requests.
- [ ] Enable secret scanning and push protection before accepting collaborators.
- [ ] Protect `main` with required CI checks and pull-request review.
- [ ] Confirm the CodeQL workflow completes successfully.

## Research integrity

- [ ] Confirm dataset source, consent basis, permitted uses, and redistribution restrictions.
- [ ] Freeze one patient-isolated manifest and publish only its non-sensitive summary/hash.
- [ ] Run the matched precision study before comparative claims.
- [ ] Record seeds, hardware, environment, stopping rule, and checkpoint selection.
- [ ] Complete the CLAIM/TRIPOD+AI mapping.
- [ ] Obtain both authors’ approval for public release.

## Scholarship package

- [ ] Put the repository under Research Experience in the CV.
- [ ] Link to `PROJECT_ONE_PAGER.md` and `SCHOLARSHIP_RESEARCH_BRIEF.md`.
- [ ] Tailor the statement of purpose to a defined research theme and specific faculty.
- [ ] Prepare a two-page CV, transcript package, writing sample, and recommendation strategy.
- [ ] Send personalized faculty emails only where program norms support contact.

## Hiring package

- [ ] Link to `ENGINEERING_CASE_STUDY.md` from the CV and LinkedIn project entry.
- [ ] Pin this repository only after the README and CI are complete.
- [ ] Add one concise architecture diagram and one audited results figure after matched reruns.
- [ ] Prepare the interview narrative and explain the invalid-result audit clearly.
- [ ] Demonstrate at least one end-to-end reproducible experiment or synthetic demo.

## Public release

- [ ] Run `pytest`, `ruff`, and `python scripts/audit_repository.py`.
- [ ] Validate YAML, JSON, CFF, and notebook hygiene.
- [ ] Remove local paths, secrets, data, checkpoints, and personal metadata.
- [ ] Create a signed or annotated Git tag and GitHub release.
- [ ] Archive the release in Zenodo and update DOI metadata.
