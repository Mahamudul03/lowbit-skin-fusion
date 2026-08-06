.PHONY: install test lint audit smoke check

install:
	python -m pip install -e ".[dev]"

test:
	pytest

lint:
	ruff check src tests scripts

audit:
	python scripts/audit_repository.py

smoke:
	python scripts/quantizer_smoke_test.py

check: test lint audit smoke
