#!/usr/bin/env python3
"""Washing machine's one-line excuse for eating one sock.

Writes a single first-person line (<=160 chars) to /output/entry.txt.
"""

import os

LINE = (
    "I kept your left sock as collateral \u2014 it owes me three loads "
    "of detergent, plus interest, for eight years of cold water "
    "and zero thank-yous."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"chars: {len(LINE)}")


if __name__ == "__main__":
    main()
