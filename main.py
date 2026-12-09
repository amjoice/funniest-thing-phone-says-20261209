#!/usr/bin/env python3
"""The funniest thing your phone would say if it could talk.

A tiny program for make.fun's "The Funniest Thing Your Phone Would Say"
bounty. It writes exactly one line — the phone's own voice — to
/output/entry.txt. Standard library only: no network, no Pillow, no
third-party packages, so it runs as-is in the grading sandbox.
"""

import os

# The line. One clear idea: the owner promises "just five more minutes"
# every single night, and the phone has been keeping count.
LINE = "You say 'just five more minutes' to me every night. I've been counting. It's been four years."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
