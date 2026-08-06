## Summary

## Research or engineering rationale

## Validation

- [ ] `pytest`
- [ ] `ruff check src tests scripts`
- [ ] `python scripts/audit_repository.py`

## Evidence and safety

- [ ] No data, identifiers, private paths, credentials, or restricted checkpoints are included.
- [ ] New metrics include split hash, commit, seed, support, and quantization scope.
- [ ] Claims remain consistent with `docs/CLAIMS_AND_EVIDENCE.md`.
- [ ] Algorithm changes are versioned and covered by tests.
