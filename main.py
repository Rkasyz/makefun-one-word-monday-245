#!/usr/bin/env python3
"""One Word Monday — entry program (make.fun program/v1).

Writes one invented word for Monday to /output/entry.txt.
Python 3 standard library only, no network, no randomness.
"""

import os

ENTRY = "Weekendlag"


def main() -> None:
    if not 1 <= len(ENTRY) <= 16:
        raise SystemExit("entry must be 1-16 characters")
    if any(ch.isspace() for ch in ENTRY):
        raise SystemExit("entry must be a single word with no spaces")
    # The gate counts characters, so a plain-ASCII entry keeps the
    # byte count equal to the character count; reject anything else.
    if not ENTRY.isascii():
        raise SystemExit("entry must be plain ASCII")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and confirm the file holds exactly the entry.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            raise SystemExit("read-back mismatch")


if __name__ == "__main__":
    main()
