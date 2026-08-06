# Notebook Archive

`legacy_public/` contains sanitized, output-free copies of the five notebooks supplied for the repository redesign. They preserve research history but are not the canonical execution path.

The public copies:

- remove all outputs and execution counts;
- replace local Windows paths with environment-backed or repository-relative paths;
- add a warning about historical evaluation issues;
- record the original filename and SHA-256 in notebook metadata.

Use `scripts/prepare_manifest.py` and `scripts/train.py` for new experiments. Source hashes and public-copy hashes are in `provenance/notebook_manifest.csv`.
