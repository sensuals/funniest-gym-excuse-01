#!/usr/bin/env python3
"""Write the chosen gym excuse to /output/entry.txt.

Stdlib only, no network, deterministic: the line is a literal.
"""

import os

LINE = "Can't go today, my gym bag filed for separation after six weeks as a laundry basket."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
