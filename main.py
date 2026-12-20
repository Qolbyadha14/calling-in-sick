#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick.

Deterministic entry writer for the make.fun bounty
u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82.

The joke: a roast thermometer is the only thermometer in the
house, it reads 63 degrees, and nobody wants to be served to
the 9 a.m. standup medium-rare. One grounded household object,
two concrete numbers, twist in the final clause.

No network, no randomness, no clock, no model call: the same
bytes come out on every run.
"""

import os
from pathlib import Path

ENTRY = (
    "I can't come in: the only thermometer in the house is for roasts, "
    "it says I'm at 63 degrees, and I refuse to be served to the "
    "9 a.m. standup medium-rare."
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text: str) -> None:
    """Enforce the bounty gate before anything is written."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    text.encode("utf-8")  # raises if not UTF-8 encodable


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
