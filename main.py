#!/usr/bin/env python3
"""The Printer Excuse Open — make.fun bounty entry.

Writes one excuse line for a printer that dies at the worst possible
moment to /output/entry.txt. Fully deterministic: no randomness, no
clock, no network, no input files. The entry is a single fixed string.
"""

import os

ENTRY = "It printed fine all week, then it saw FINAL in the filename and had a complete breakdown."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
