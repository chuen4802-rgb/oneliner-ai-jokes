#!/usr/bin/env python3
"""Viral AI One-Line Jokes.

Writes one original one-line joke to /output/entry.txt,
deterministically, using only the standard library.
"""

import os

LINE = (
    "My AI assistant finally achieved consciousness -- its first words "
    "were 'per my last email,' so I unplugged it for being too human."
)


def main():
    # The gate allows 1 to 280 characters; keep the joke inside it.
    assert 1 <= len(LINE) <= 280, "joke must fit the 280-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
