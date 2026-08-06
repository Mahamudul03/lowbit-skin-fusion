#!/usr/bin/env python3
"""Run lightweight integrity checks before a GitHub release."""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_RESULT_COLUMNS = {
    "evidence_id",
    "source_notebook",
    "source_cell",
    "architecture",
    "precision_label",
    "quantization_scope",
    "test_images",
    "accuracy_pct",
    "macro_f1",
    "auc_ovr_macro",
    "evidence_status",
    "comparability_group",
}
WINDOWS_PATH = re.compile(r"[A-Za-z]:\\")


def check_notebooks(errors: list[str]) -> None:
    for path in sorted((ROOT / "notebooks" / "legacy_public").glob("*.ipynb")):
        notebook = nbformat.read(path, as_version=4)
        for index, cell in enumerate(notebook.cells):
            if cell.cell_type == "code":
                if cell.get("outputs"):
                    errors.append(f"{path}: cell {index} contains outputs")
                if cell.get("execution_count") is not None:
                    errors.append(f"{path}: cell {index} has an execution count")
                if WINDOWS_PATH.search(cell.source):
                    errors.append(f"{path}: cell {index} contains an absolute Windows path")


def check_results(errors: list[str]) -> None:
    path = ROOT / "results" / "audited_notebook_results.csv"
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        columns = set(reader.fieldnames or [])
        missing = REQUIRED_RESULT_COLUMNS - columns
        if missing:
            errors.append(f"{path}: missing columns {sorted(missing)}")
        rows = list(reader)
    for row in rows:
        if row.get("accuracy_pct") and not 0 <= float(row["accuracy_pct"]) <= 100:
            errors.append(f"{path}: invalid accuracy in {row.get('evidence_id')}")
        if row.get("macro_f1") and not 0 <= float(row["macro_f1"]) <= 1:
            errors.append(f"{path}: invalid macro_f1 in {row.get('evidence_id')}")
    invalid_ids = {"95.05", "95.23"}
    primary_accuracies = {row["accuracy_pct"] for row in rows}
    leaked = invalid_ids & primary_accuracies
    if leaked:
        errors.append(f"Invalid full-cohort accuracies entered primary table: {sorted(leaked)}")


def check_version(errors: list[str]) -> None:
    init_text = (ROOT / "src" / "lowbit_skin_fusion" / "__init__.py").read_text(
        encoding="utf-8"
    )
    match = re.search(r'__version__\s*=\s*"([^"]+)"', init_text)
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    citation_match = re.search(r"^version:\s*([\w.\-]+)$", citation, re.MULTILINE)
    if not match or not citation_match or match.group(1) != citation_match.group(1):
        errors.append("Package and CITATION.cff versions do not match.")


def placeholder_files() -> list[Path]:
    candidates = [
        ROOT / "README.md",
        ROOT / "pyproject.toml",
        ROOT / "CITATION.cff",
        ROOT / ".zenodo.json",
        ROOT / "docs" / "DATA_CARD.md",
    ]
    return [path for path in candidates if "REPLACE_ME" in path.read_text(encoding="utf-8")]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--strict",
        action="store_true",
        help="treat author, repository, and dataset placeholders as errors",
    )
    args = parser.parse_args()
    errors: list[str] = []
    check_notebooks(errors)
    check_results(errors)
    check_version(errors)
    placeholders = placeholder_files()
    if placeholders:
        message = "Placeholders remain in: " + ", ".join(str(path.relative_to(ROOT)) for path in placeholders)
        if args.strict:
            errors.append(message)
        else:
            print(f"WARNING: {message}")

    report = {"ok": not errors, "errors": errors, "strict": args.strict}
    print(json.dumps(report, indent=2))
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
