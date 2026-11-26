#!/usr/bin/env python3
"""Famous Last Words at 1 Percent — make.fun entry.

Writes the funniest possible one-line farewell a phone could say as its
battery hits 1 percent, to /output/entry.txt (1-199 characters, one line).
"""

import os

ENTRY = "Battery at 1%. If anyone asks, I died heroically. I didn't. I died watching cat videos at 3 a.m."


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry must be 1-199 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
