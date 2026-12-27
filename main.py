#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note.

Writes the final one-line entry (154 characters, family-friendly) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), exactly one line with
no trailing newline. Standard library only.
"""

import os

ENTRY = (
    "Review: Exceeds expectations \u2014 last cup taken. "
    "Needs improvement \u2014 refilling, arithmetic "
    "(two drops \u2260 a pot), eye contact. "
    "Promotion to decaf pending. \u2014HR"
)


def main() -> None:
    # One line, no trailing newline: the note is the whole entry.
    assert "\n" not in ENTRY and len(ENTRY) == 154
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
