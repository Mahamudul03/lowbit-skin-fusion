# GitHub Publishing Steps

## 1. Complete identity fields

Replace `REPLACE_ME` in `README.md` and `pyproject.toml`. Add valid ORCID identifiers and a professional contact method. Confirm author order and public-release approval with both authors.

## 2. Complete data governance

Fill the dataset source, citation, license, consent basis, allowed uses, and redistribution restrictions in `docs/DATA_CARD.md`. Do not publish raw images, identifiers, manifests, or checkpoints unless permission is explicit.

## 3. Create the repository

Recommended repository name: `lowbit-skin-fusion`.

Recommended description:

> Patient-isolated precision stress testing of image–age fusion under FP32, FP16, INT8-like, and three-bit-style bottleneck conditions.

Recommended topics:

`quantization`, `medical-imaging`, `multimodal-learning`, `pytorch`, `reproducible-research`, `class-imbalance`, `efficient-ai`

## 4. Validate locally

```bash
PYTHONPATH=src pytest
PYTHONPATH=src python scripts/quantizer_smoke_test.py
PYTHONPATH=src python scripts/audit_repository.py
ruff check src tests scripts
```

The offline package used to prepare this release did not contain Ruff, so run the lint command locally or through GitHub Actions before publication.

## 5. Initialize and push

```bash
git init
git add .
git commit -m "Release dual-audience research portfolio v0.2.0"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/lowbit-skin-fusion.git
git push -u origin main
```

## 6. Configure the landing experience

- Confirm the README renders correctly, including Mermaid.
- Add a social preview image in repository settings.
- Enable Issues and Discussions only if you plan to maintain them.
- Pin the repository on your profile after the documentation and CI pass.
- Create a profile README repository matching your GitHub username and adapt `portfolio/GITHUB_PROFILE_README_TEMPLATE.md`.
- Optionally publish `docs/` through GitHub Pages using `docs/index.md` as the landing page.
- Enable Dependabot alerts, secret scanning, push protection, and private vulnerability reporting where available.
- Protect `main` and require the CI and CodeQL checks before merge.

## 7. Keep private or make public deliberately

A private repository can be shared with selected supervisors or collaborators. Before changing visibility to public, review dataset terms, intellectual property, journal policy, institutional ownership, patent considerations, privacy, and co-author approval.

## 8. Create a versioned release

```bash
git tag -a v0.2.0 -m "Dual-audience research and engineering portfolio"
git push origin v0.2.0
```

Create a GitHub Release from the tag and summarize evidence boundaries, known limitations, and validation results.

## 9. Archive with Zenodo

After the repository is public and the metadata is complete:

1. connect GitHub to Zenodo;
2. enable the repository;
3. create or process the GitHub release;
4. verify author, affiliation, license, keywords, and description;
5. add the resulting DOI to `CITATION.cff`, `.zenodo.json`, the README, CV, and manuscript.

## 10. Profile and application use

GitHub recommends highlighting a small number of strongest projects. Pin three to five repositories relevant to the role and link directly to the project one-pager or engineering case study. For scholarship applications, use the repository as supporting evidence alongside the statement of purpose, CV, recommendations, transcripts, and faculty-fit narrative.

## Official guidance

- GitHub repository best practices: https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories
- GitHub profile and résumé: https://docs.github.com/en/account-and-profile/tutorials/using-your-github-profile-to-enhance-your-resume
- Profile README: https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme
- Zenodo GitHub integration: https://help.zenodo.org/docs/github/
