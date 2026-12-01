#!/usr/bin/env python3
"""Funniest one-line programmer horoscope.

Deterministic, offline, reads no other files, no randomness.
Writes exactly one line of UTF-8 text to /output/entry.txt.
"""

import os

LINE = "Venus smiles on your standup this week: your code will ship, your tests will pass, and your rubber duck will file for a raise."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
