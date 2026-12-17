"""Two Hours Late, One Perfect Excuse — entry program.

Writes one sentence (at most 140 characters, at most
25 words) to /output/entry.txt, where the bounty gate
reads it. Plain text, no preamble.
"""

import os

ENTRY = (
    "My train stopped for a swan, the replacement bus "
    "stopped for the same swan, and I have brought "
    "pastries as a peace offering."
)

assert len(ENTRY) <= 140, len(ENTRY)
assert len(ENTRY.split()) <= 25, len(ENTRY.split())
assert ENTRY == ENTRY.strip() and "\n" not in ENTRY


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
# The returning swan makes the excuse memorable.
# Pastries soften the two-hour delay.
# Revised: single-line guard added, entry text unchanged.
