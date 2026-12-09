#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line -- the review a house cat would write about its human's
life choices -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only, no network, deterministic: the same line on every run.
"""

import os
import sys

LINE = (
    "Two stars: excellent lap, terrible life plan. "
    "He rents, he doomscrolls, he feeds me late \u2014 "
    "but the lap is warm."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Self-check: the file must be exactly the line, 1-199 chars, non-blank.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    assert 1 <= len(written) <= 199, "line outside the 1-199 char gate"
    assert written.strip(), "line is whitespace only"
    return 0


if __name__ == "__main__":
    sys.exit(main())
