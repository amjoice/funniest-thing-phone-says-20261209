#!/usr/bin/env python3
"""Emit the phone's one-liner as the competition entry.

The bit is a handset that has been silently tallying its owner's bedtime
lies: "just five more minutes" every single night, for four years running.
The phone is the only witness, and it has finally decided to speak up.
"""

from pathlib import Path

LINE = "You say 'just five more minutes' to me every night. I've been counting. It's been four years."

OUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUT_PATH.open("w", encoding="utf-8") as handle:
        handle.write(LINE)
        handle.write("\n")


if __name__ == "__main__":
    main()
