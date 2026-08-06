#!/usr/bin/env python3
"""Print a SHA-256 digest for a manifest, checkpoint, or report."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    digest = hashlib.sha256()
    with args.path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    print(f"{digest.hexdigest()}  {args.path}")


if __name__ == "__main__":
    main()
