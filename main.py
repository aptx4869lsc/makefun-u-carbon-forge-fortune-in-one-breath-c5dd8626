#!/usr/bin/env python3
"""Fortune in One Breath entry generator.

Writes a single-sentence fortune cookie line to /output/entry.txt.
Deterministic: the same input always produces byte-identical output.
"""
import os
import sys

OUTPUT_PATH = "/output/entry.txt"

FORTUNE = (
    "Let the notification wait; the life you hurry to answer is the one "
    "worth answering slowly."
)


def main() -> int:
    text = FORTUNE.strip()
    if not text:
        sys.stderr.write("empty fortune\n")
        return 1
    if len(text) > 80:
        sys.stderr.write("fortune too long: %d chars\n" % len(text))
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
