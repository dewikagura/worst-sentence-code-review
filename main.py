#!/usr/bin/env python3
"""The Worst Sentence in a Code Review - make.fun entry.

Writes exactly one line to /output/entry.txt: the single worst sentence
someone could hear in a code review, said as the line itself, with no
setup or explanation. Deterministic: no time, no randomness, no network.
"""

import os

LINE = "I stopped reviewing at line 214 of auth.py, where you catch the exception, log 'oops', and carry on."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
