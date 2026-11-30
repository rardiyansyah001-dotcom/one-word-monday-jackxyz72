#!/usr/bin/env python3
"""One Word for Monday: Wonday.

The entry program writes a single fresh name for Monday to
/output/entry.txt. The word is Wonday: the week opens on a won day.
Two syllables, brisk rather than gloomy, and it drops into any
sentence where Monday goes — "See you Wonday", "Wonday morning",
"next Wonday" — with no explanation needed.
"""

import os

WORD = "Wonday"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not WORD.isalpha() or not (1 <= len(WORD) <= 20):
        raise ValueError("entry word must be one word of 1-20 letters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(WORD)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
