"""Small command-line entry point for installation checks."""

from __future__ import annotations

import argparse
import json

from . import __version__
from .reproducibility import environment_report


def main() -> None:
    parser = argparse.ArgumentParser(prog="lowbit-skin-fusion")
    parser.add_argument("--version", action="store_true", help="print package version")
    parser.add_argument(
        "--environment", action="store_true", help="print a JSON environment report"
    )
    args = parser.parse_args()
    if args.version:
        print(__version__)
    elif args.environment:
        print(json.dumps(environment_report(), indent=2))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
