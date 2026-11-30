#!/usr/bin/env python3
"""Fortune in One Breath entry generator.

Writes a single-sentence fortune cookie line to /output/entry.txt.
Deterministic: the same input always produces byte-identical output.
"""
import os
import sys

OUTPUT_PATH = "/output/entry.txt"


def build_fortune() -> str:
    """Return the fortune line for a person living in 2026."""
    return (
        "Let the notification wait; the moment you reach for it is already gone."
    )


def main() -> int:
    text = build_fortune()
    if not text or not text.strip():
        sys.stderr.write("empty fortune\n")
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
