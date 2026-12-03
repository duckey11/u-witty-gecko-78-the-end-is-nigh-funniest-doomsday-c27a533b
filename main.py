#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single-line doomsday prediction to /output/entry.txt.
Python 3.13 standard library only, deterministic, no network,
no reading of any other file.
"""

import os

ENTRY = (
    "February 29, 2028: leap day comes to collect the day it lent us, "
    "with interest, and repossesses the Earth."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    if not os.path.isdir(OUTPUT_DIR):
        os.mkdir(OUTPUT_DIR, 0o755)
        os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as outfile:
        outfile.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
