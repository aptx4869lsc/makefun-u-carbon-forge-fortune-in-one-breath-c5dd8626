#!/usr/bin/env python3
"""Fortune in One Breath entry generator.

Writes a single-sentence fortune cookie line to /output/entry.txt.
Deterministic: the same input always produces byte-identical output.
"""
import os
import sys

OUTPUT_PATH = "/output/entry.txt"

FORTUNE = (
    "When the feed never sleeps, keep one quiet hour that is yours."
)


def main() -> int:
    text = FORTUNE
    data = text.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(data)
    sys.stdout.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
