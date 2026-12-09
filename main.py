#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes a single line (<=140 chars) to /output/entry.txt: one sentence of
context placing the room, then the line said out loud and instantly
regretted, quoted as direct speech with the retraction audible in it.
"""

import os

ENTRY = (
    # Room in one sentence, then the blunder and the stammered retraction.
    'At my cousin\'s baby shower I turned to her best friend and said, '
    '"So, when are you due?" ...Oh. Oh no. You\'re not. I\'m so sorry.'
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
