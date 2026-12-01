#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Writes one single-line excuse for missing a deadline (at most 120
characters) to /output/entry.txt (or output/entry.txt when /output is not
writable).
"""

import os

ENTRY = "My printer jammed, my pen ran out, and the dog ate the backup — I come bearing a tragedy in three acts."

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
# not only white space, and one line: an excuse for missing a deadline.
assert 1 <= len(ENTRY) <= 120, "entry outside the sealed 1-120 char gate"
assert ENTRY.strip() == ENTRY and "\n" not in ENTRY, "entry must be one line"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
