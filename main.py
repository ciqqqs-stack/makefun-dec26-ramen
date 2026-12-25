#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Bowl of Ramen — make.fun entry."""

import os
from pathlib import Path

LINE = (
    "Toast 2tbsp miso in sesame oil till brick-red, whisk in 500ml chicken "
    "stock simmered 15min with ginger+shiitake, pour over 120g fresh ramen "
    "noodles boiled 90s, top 6½min egg, chashu, scallions, corn."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Return ``line`` if it meets the bounty constraints, else raise.

    The gate reads the raw text, so the line must be non-empty, a single
    line, at most 200 characters, free of leading/trailing padding, and
    not wrapped in quotes.
    """
    if not line.strip():
        raise ValueError("line must not be empty or all whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no newline characters)")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, "
            f"{len(line) - MAX_CHARS} over the {MAX_CHARS} limit"
        )
    if len(line) >= 2 and line[0] == line[-1] and line[0] in ("'", '"'):
        raise ValueError("line must not be wrapped in quotes")
    return line


def write_entry(output_dir: Path, line: str = LINE) -> Path:
    """Validate ``line`` and write it plus a trailing newline to entry.txt."""
    validate(line)
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(line + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(output_dir)
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
