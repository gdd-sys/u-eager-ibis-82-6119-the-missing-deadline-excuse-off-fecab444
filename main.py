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
    # Self-check against the gate before writing: one sentence,
    # at most 30 words, 1-200 characters, not only whitespace.
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert len(words) <= 30, "entry must be at most 30 words"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), (
        "entry must be exactly one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify what was written is exactly the entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
