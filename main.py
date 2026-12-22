#!/usr/bin/env python3
"""Write a one-line excuse for wearing pajamas all day to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "My jeans unionized and went on strike until I stop skipping "
    "leg day, so my pajamas are covering their shift."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
