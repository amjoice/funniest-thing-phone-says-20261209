#!/usr/bin/env python3
"""One line from a phone that has been keeping count.

Writes the line to /output/entry.txt. Stdlib only.
"""
from pathlib import Path

LINE = "You say 'just five more minutes' to me every night. I've been counting. It's been four years."

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
