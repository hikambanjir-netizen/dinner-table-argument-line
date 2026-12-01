#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The Salter's Confession -- The Dinner Table Argument Line.

Writes one plain-text sentence, a single line, giving an unpopular food
opinion that could spark an argument at any dinner table, to
$MAKEFUN_OUTPUT_DIR/entry.txt. Pure standard library.
"""

import os
import sys

LINE = (
    "The person who salts their food before tasting it is confessing "
    "they never trusted the cook in the first place."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = LINE.strip()
    # Gate self-check: one line, 1-180 chars, non-whitespace only.
    if not text or len(text) > 180 or "\n" in text:
        print(f"entry invalid: {len(text)} chars", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt: {len(text)} chars, 1 line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
