#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

One text message from a thirsty houseplant to its owner after a week
without water. Written to /output/entry.txt. Deterministic, no network,
no randomness.
"""

import os

ENTRY = (
    "It's day seven without water. I'm so dry my leaves are auditioning "
    "for a nature documentary about deserts."
)

OUTPUT_PATH = "/output/entry.txt"

# The competition allows at most 20 words in a single line.
MAX_WORDS = 20
MAX_CHARS = 600


def build_entry() -> str:
    return ENTRY


def main() -> None:
    text = build_entry()
    words = text.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(f"entry has {len(words)} words, over the {MAX_WORDS}-word limit")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry must be 1-600 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
