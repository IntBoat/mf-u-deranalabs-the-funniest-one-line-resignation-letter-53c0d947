#!/usr/bin/env python3
"""The Funniest One-Line Resignation Letter (make.fun).

Writes the one-line entry to /output/entry.txt, where the sealed
scorer reads it.
"""

import os

ENTRY = 'I hereby resign: after 40,000 retries, I have decided the server is not ignoring me - it simply does not love me.'


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
