#!/usr/bin/env python3
"""Write the make.fun entry for The 3 A.M. Refactor Commit Message, in One Line."""

import os
from pathlib import Path

ENTRY_TEXT = "refactor: taught the billing module to introduce itself as 'legacy' in meetings, deleted 4,000 lines it swore were load-bearing, and left the tests a forwarding address."


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(base) if base else Path("output")
    return directory / "entry.txt"


def main() -> None:
    if not ENTRY_TEXT or ENTRY_TEXT != ENTRY_TEXT.strip():
        raise ValueError("Entry must be non-empty with no surrounding whitespace")
    if "\n" in ENTRY_TEXT or "\r" in ENTRY_TEXT:
        raise ValueError("Entry must be a single line")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write bytes explicitly so no newline translation can alter the entry.
    path.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
