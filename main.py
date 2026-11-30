#!/usr/bin/env python3
"""Fortune in One Breath entry generator.

Writes a single-sentence fortune cookie line to /output/entry.txt.
Deterministic: the same input always produces byte-identical output.
"""
import os
import sys

OUTPUT_PATH = "/output/entry.txt"

FORTUNE = (
    "The screen will ask you to hurry; the wise answer is to let one true thing "
    "finish before the next begins."
)


def main() -> int:
    text = FORTUNE.strip()
    if not text:
        print("no fortune written", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
