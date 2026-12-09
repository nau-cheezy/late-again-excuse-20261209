#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes the funniest single excuse for arriving late -- one sentence,
under 140 characters -- to $MAKEFUN_OUTPUT_DIR/entry.txt and prints it.
"""

import os
import sys

ENTRY = (
    "I would have been on time, but my bed held me hostage and "
    "demanded five more minutes \u2014 negotiations took an hour."
)

MAX_CHARS = 140


def main() -> int:
    if len(ENTRY) >= MAX_CHARS:
        print(f"FAIL: entry is {len(ENTRY)} chars, limit is under {MAX_CHARS}",
              file=sys.stderr)
        return 1
    if ENTRY.count(".") != 1 or "\n" in ENTRY:
        print("FAIL: entry must be exactly one sentence on one line",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
