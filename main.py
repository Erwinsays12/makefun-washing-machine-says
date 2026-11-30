#!/usr/bin/env python3
"""Write the washing machine's funniest line to /output/entry.txt.

The line is the champion of a 15-candidate pool, picked by an internal
head-to-head tournament scored on the competition's own rubric: it could
only be a washing machine talking (a bath is what a washer does), the laugh
turns twice ("You're welcome" -> "It didn't survive"), and the smug voice
holds from the first word to the last.
"""

import os

LINE = "You left your phone in your pocket again. I gave it a bath. You're welcome. It didn't survive."


def main() -> None:
    # The gate accepts 1 to 280 characters; fail loudly instead of
    # shipping an entry the judge would never see.
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"entry is {len(LINE)} characters, outside 1-280")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
