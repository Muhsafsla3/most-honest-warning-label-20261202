#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun bounty entry.

Writes the entry (a single-line warning label, at most 25 words) to
/output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt when set.
Deterministic: identical bytes on every run.
"""

import os

ENTRY = (
    "WARNING: This human will say 'I'm fine' "
    "while visibly falling apart."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
