# Contributing

## Principles

Contributions must preserve the distinction between observed evidence, proposed methods, and deployment claims. Medical, novelty, efficiency, and superiority claims require traceable evidence.

## Development setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\Activate.ps1
pip install -e ".[dev]"
pytest
ruff check src tests scripts
python scripts/audit_repository.py
```

## Pull requests

A pull request should:

- explain the research or engineering problem;
- include tests for changed behavior;
- update configurations and documentation when experiment semantics change;
- avoid committing data, manifests, images, checkpoints, or local paths;
- identify whether results are held-out, validation, training, synthetic, or exploratory;
- attach machine-readable reports for new experiments;
- state the split-manifest hash, code commit, seed, and hardware for performance numbers.

## Quantizer changes

Version any change to centroid values, transform order, residual scaling, norm restoration, or STE behavior. Do not silently change the reference transform-residual condition implementation.

## Result changes

Do not edit historical values to make them look consistent. Add a new evidence table with clear provenance. Invalid or superseded results remain in the exclusion ledger.
