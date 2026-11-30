#!/usr/bin/env python3
"""Fortune in One Breath entry generator.

Writes a single-sentence fortune cookie line to /output/entry.txt.
Deterministic: the same input always produces byte-identical output.
"""
import os
import sys

OUTPUT_PATH = "/output/entry.txt"

FORTUNE = (
    "Hold the pause before you answer; the screen will still be there."
)


def main() -> int:
    text = FORTUNE
    if len(text) < 1 or len(text) > 80:
        print("fortune length out of range", file=sys.stderr)
        return 1
    if text.strip() != text:
        print("fortune is only white space", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
