"""One-line excuse for calling in sick (make.fun entry).

Writes a single deterministic line to /output/entry.txt.
Gate: UTF-8 text, 1-160 characters, not only whitespace.
"""

import os

ENTRY = (
    "My doctor had no slots until Thursday, so the vet saw me: "
    "kennel cough, strict rest, and a bill for one 12-kilo beagle "
    "who must stop sniffing coworkers hello."
)


def main() -> None:
    # Self-validate the published gate before writing anything:
    # 158/160 characters, exactly one line, no surrounding space.
    assert len(ENTRY) == 158, len(ENTRY)
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
