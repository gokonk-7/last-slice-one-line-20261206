#!/usr/bin/env python3
"""Last Slice, One Line -- make.fun entry.

Writes exactly one line, in the voice of the last slice of pizza left
in the box that nobody took, to /output/entry.txt.

Deterministic, no network, no secrets.
"""

import os

ENTRY = (
    "They shut the lid at midnight and left me the box, the dark and the "
    "fridge light \u2014 turns out being last was the upgrade."
)


def main() -> None:
    # Gate: exactly one line, 1-140 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
