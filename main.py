#!/usr/bin/env python3
"""The Funniest Excuse for Calling in Sick (make.fun).

Writes exactly one line of text (max 160 characters) to
/output/entry.txt, per the bounty gate. The excuse avoids the
saturated sick-day vehicles (plain flu/fever claims, doctor's
notes, cats, alarms, tested-positive jokes) and uses a grounded,
nearly untouched one instead: the kitchen roast thermometer,
the only thermometer in the house.

Deterministic: no network, no randomness, no clock, no model call.
"""

import os

ENTRY = (
    "I can't come in: the only thermometer in the house is for "
    "roasts, it says I'm at 63 degrees, and I refuse to be "
    "served to the 9 a.m. standup medium-rare."
)


def validate(entry: str) -> None:
    """Check the entry against the published gate before writing.

    Gate: UTF-8 text of 1-160 characters, not only white space.
    The judge also wants it truly one line, so reject newlines
    too. The entry above is 153 characters: nearly the full
    budget, with concrete numbers (63 degrees, the 9 a.m.
    standup), a believable household object (the roast
    thermometer), and the twist saved for the final clause
    (served medium-rare).
    """
    assert entry.strip(), "entry must not be blank"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert 1 <= len(entry) <= 160, f"entry is {len(entry)} chars, gate is 1-160"
    entry.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
