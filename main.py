#!/usr/bin/env python3
"""Typing Dots, Then Nothing: one line, written to entry.txt.

The line: eight minutes of Mom's typing dots, a confession that cannot
be taken back, and one thumbs-up.
"""

import os
import sys

LINE = (
    "Mom typed for eight minutes, stopped, and I confessed denting "
    "her Camry in 2019; then she sent one thumbs-up."
)


def main() -> int:
    # Audit pass: mirror the sealed gate exactly — UTF-8 text, one line,
    # 1-140 characters, not only whitespace, no control characters.
    if (
        not LINE.strip()
        or "\n" in LINE
        or not 1 <= len(LINE) <= 140
        or any(ord(ch) < 32 for ch in LINE)
    ):
        print("line failed the 1-140 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
