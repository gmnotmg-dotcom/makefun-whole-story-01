#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes one original one-line story (a character, a turn, and an ending
that lands) to /output/entry.txt. Stdlib only, fully deterministic.
"""

import os

STORY = (
    "For twenty years the night watchman waved at the guard in the booth "
    "across the street, and the night the booth came down he learned "
    "the man who had waved back was only his own reflection."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
