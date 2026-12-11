#!/usr/bin/env python3
"""Bounty entry: write the laptop's dying one-liner to /output/entry.txt.

The entry is first-person last words from the laptop itself. Everything here is
stdlib-only and deterministic: running twice yields byte-identical output.
"""

import os

# The dying fan is reframed as applause for the absurd 47-tab workload.
LINE = "My fan wasn't screaming—it was applauding your 47 tabs."
MAX_CHARS = 120
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def _validate(line: str) -> None:
    """Reject empty, overlong, or multi-line entries."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def _write_entry(line: str) -> None:
    """Write exactly `line` with no trailing newline, creating /output if needed."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)


def main() -> None:
    _validate(LINE)
    _write_entry(LINE)


if __name__ == "__main__":
    main()
