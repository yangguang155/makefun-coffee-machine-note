#!/usr/bin/env python3
"""make.fun entry: Two Drops Left — The Passive-Aggressive Coffee Machine Note.

Writes the final one-line entry (154 characters, family-friendly) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), exactly one line with
no trailing newline. Standard library only.
"""

import os

ENTRY = "Review: Exceeds expectations \u2014 last cup taken. Needs improvement \u2014 refilling, arithmetic (two drops \u2260 a pot), eye contact. Promotion to decaf pending. \u2014HR"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
