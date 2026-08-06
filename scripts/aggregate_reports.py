#!/usr/bin/env python3
"""Aggregate machine-readable experiment reports into one CSV."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reports", type=Path, default=Path("artifacts/reports"))
    parser.add_argument("--output", type=Path, default=Path("artifacts/matched_results.csv"))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows = []
    for path in sorted(args.reports.glob("*.json")):
        report = json.loads(path.read_text(encoding="utf-8"))
        config = report["config"]
        metrics = report["test_metrics"]
        bootstrap = report.get("patient_bootstrap", {})
        rows.append(
            {
                "experiment": report["experiment"],
                "backbone": config["model"]["backbone"],
                "precision": config["model"]["precision"],
                "quantizer": config["model"]["quantizer"],
                "seed": config["seed"],
                "manifest_sha256": report.get("manifest_sha256"),
                "code_commit": report.get("code_commit"),
                "accuracy": metrics["accuracy"],
                "macro_f1": metrics["macro_f1"],
                "weighted_f1": metrics["weighted_f1"],
                "macro_recall": metrics["macro_recall"],
                "auc_ovr_macro": metrics["auc_ovr_macro"],
                "accuracy_ci_lower": bootstrap.get("accuracy", {}).get("lower"),
                "accuracy_ci_upper": bootstrap.get("accuracy", {}).get("upper"),
                "macro_f1_ci_lower": bootstrap.get("macro_f1", {}).get("lower"),
                "macro_f1_ci_upper": bootstrap.get("macro_f1", {}).get("upper"),
                "report_path": str(path),
            }
        )
    if not rows:
        raise SystemExit(f"No JSON reports found under {args.reports}")
    output = pd.DataFrame(rows).sort_values(["backbone", "precision", "seed"])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    output.to_csv(args.output, index=False)
    print(output.to_string(index=False))
    print(f"\nWrote {args.output}")


if __name__ == "__main__":
    main()
