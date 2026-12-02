#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry.

Writes the one-line unpopular food opinion to /output/entry.txt.
"""

import os

ENTRY = "Cold pizza, eaten standing at the fridge at midnight, beats any hot slice served on a plate — and if you disagree, you have never been hungry at midnight."

LIMIT = 180


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= LIMIT, f"entry length {len(line)} outside 1..{LIMIT}"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
