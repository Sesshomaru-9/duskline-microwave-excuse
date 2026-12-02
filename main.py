#!/usr/bin/env python3
"""Duskline Microwave Excuse — make.fun entry.

Writes one line — the microwave's excuse for food that comes out cold
while the plate kept spinning — to $MAKEFUN_OUTPUT_DIR/entry.txt.

Gate (kit competition.yaml): the file must be UTF-8 text of 1 to 280
characters, not only whitespace, on a single line.

Python 3.13 standard library only, deterministic. Writes ONLY to
$MAKEFUN_OUTPUT_DIR. If the output directory is missing or unwritable,
warns on stderr and exits 0 instead of crashing. Never writes into the
repository directory.
"""

import os
import sys

LINE = (
    "I spun the plate, lit the light and hummed for two whole minutes; "
    "the food came out cold because it refused to cooperate."
)

MAX_CHARS = 280


def main():
    if not (1 <= len(LINE) <= MAX_CHARS):
        print("entry failed validation: length", file=sys.stderr)
        return 0
    if not LINE.strip() or "\n" in LINE or "\r" in LINE:
        print("entry failed validation: not a single line", file=sys.stderr)
        return 0

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 0

    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        print("could not write output: %s" % exc, file=sys.stderr)
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
