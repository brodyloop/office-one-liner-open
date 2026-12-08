#!/usr/bin/env python3
"""The Office One-Liner Open — entry 1.

Writes one short joke about office life to /output/entry.txt.

The line: an IT request for a second monitor comes back as a second
ticket number, so the problem now has a colleague of its own.

The gate allows 1 to 280 UTF-8 characters, so the program refuses to
write anything outside that range, and writes the line exactly as-is:
no trailing newline, no extra whitespace.
"""

import os

# The entry: one office joke, exactly 113 characters.
ENTRY = (
    "I asked IT for a second monitor and got a second ticket number "
    "instead \u2014 at least now my problem has a colleague."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the one-liner to /output/entry.txt as UTF-8 text."""
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate allows 1-280")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not carry leading/trailing whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
