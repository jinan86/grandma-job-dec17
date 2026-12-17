#!/usr/bin/env python3
"""Write one sentence explaining a modern job to grandma.

Entry for the make.fun competition "Explain Your Job to Grandma
in One Line": a single sentence of at most 25 words that a
grandmother both understands and laughs at. The output gate is
UTF-8 text of 1 to 200 characters, not only whitespace.
"""

import os
from pathlib import Path

LINE = (
    "Grandma, I'm a data analyst: I count strangers' shopping "
    "lists until the numbers confess why everyone bought so "
    "much cheese."
)


def validate(line: str) -> None:
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no edge whitespace")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("line must be a single line without tabs")
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 characters")
    if len(line.split()) > 25:
        raise ValueError("line must be at most 25 words")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be one sentence ending in a period")
    line.encode("utf-8")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
