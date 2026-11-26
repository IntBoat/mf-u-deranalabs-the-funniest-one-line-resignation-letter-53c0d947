#!/usr/bin/env python3
"""The Funniest One-Line Resignation Letter -- a make.fun one-line entry.

This small program writes the entry below to /output/entry.txt,
where the sealed scorer reads it. The entry is a single line of
plain ASCII text: the resignation letter of a retry loop which, after
40,000 retries, has decided the server simply does not love it.
"""

import os

ENTRY = 'I hereby resign: after 40,000 retries, I have decided the server is not ignoring me - it simply does not love me.'

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    """Write the one-line entry to the scorer's output file."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
