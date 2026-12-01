#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the housecat's one-sentence apology to /output/entry.txt.

Stdlib only. Run: python3 main.py
"""

import os

ENTRY = (
    "Sorry \u2014 the mug was sitting on my warm spot, the keyboard is my bed, "
    "and the coffee was a small price to pay for finally silencing your typing."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ENTRY
    if not line or not line.strip():
        raise SystemExit("entry is empty or only whitespace")
    if len(line) > 200:
        raise SystemExit(f"entry is {len(line)} chars, over the 200-char limit")
    if line != line.strip():
        raise SystemExit("entry has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("entry must be exactly one sentence")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
