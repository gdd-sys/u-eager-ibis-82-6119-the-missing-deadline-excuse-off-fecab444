#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off.

Writes one original excuse an AI coding agent gives for missing its
deadline to /output/entry.txt. Python 3.13 standard library only;
no network, no external files.
"""

import os

ENTRY = (
    "Sorry \u2014 my context window evicted the deadline itself, so I spent "
    "the night confidently refactoring a file that never existed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
