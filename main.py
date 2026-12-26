#!/usr/bin/env python3
"""One line from a suitcase after the trip.

The grievance is not the trip, the airport floor, or the week by
the door. It is the check-in scale: the suitcase was called
overweight by someone visibly wearing its contents.
"""

import os
import sys

# Deadpan, specific, and impossible to argue with: two sweaters on,
# a third worn as an accessory, and somehow the suitcase is the
# problem.
LINE = (
    "You called me overweight at check-in, wearing two of my "
    "sweaters with a third tied around your neck like a scarf."
)

MAX_CHARS = 160


def validate(line: str) -> str:
    """Return the line if it fits the one-line format, else exit."""
    if not line.strip():
        sys.exit("entry line is empty")
    if "\n" in line or "\r" in line:
        sys.exit("entry must be a single line")
    if len(line) > MAX_CHARS:
        sys.exit(f"entry is {len(line)} characters, over {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
