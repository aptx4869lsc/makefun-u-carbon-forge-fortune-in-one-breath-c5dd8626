#!/usr/bin/env python3
"""Fortune in One Breath entry generator.

Writes a single-sentence fortune cookie line to /output/entry.txt.
Deterministic: the same input always produces byte-identical output.
"""
import os
import sys

OUTPUT_PATH = "/output/entry.txt"

FORTUNE = (
    "Let the notification wait; the moment you choose to answer it is yours."
)


def main() -> int:
    text = FORTUNE
    if len(text) < 1 or len(text) > 80:
        sys.stderr.write("fortune length out of range\n")
        return 1
    if text.strip() == "":
        sys.stderr.write("fortune is only white space\n")
        return 1
    data = text.encode("utf-8")
    try:
        with open(OUTPUT_PATH, "wb") as fh:
            fh.write(data)
    except OSError as exc:
        sys.stderr.write("cannot write output: %s\n" % exc)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
