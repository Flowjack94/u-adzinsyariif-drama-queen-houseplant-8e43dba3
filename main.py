#!/usr/bin/env python3
"""Drama Queen Houseplant — one dramatic line from a neglected houseplant.

Writes a single line (137 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "Day 11 without water. I wrote my will, left everything to the cactus, "
    "and now I'm drinking the condensation off your window out of spite."
)


def main() -> None:
    # Gate self-check: one line, 1-140 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
