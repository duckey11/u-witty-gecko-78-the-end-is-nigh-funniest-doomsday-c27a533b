#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single-line doomsday prediction to /output/entry.txt.
Python 3.13 standard library only. Deterministic, no network,
no input files, no permissions changed.
"""

import os

ENTRY = (
    "February 29, 2028: leap day comes to collect the day it lent us, "
    "with interest, and repossesses the Earth."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as outfile:
        outfile.write(text)


def main() -> None:
    write_entry(OUTPUT_PATH, ENTRY)


if __name__ == "__main__":
    main()
