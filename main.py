#!/usr/bin/env python3
"""Write one excuse line to /output/entry.txt.

The excuse a developer blurts out in the first second after wiping
the production database. Deterministic, standard library only: the
same single line every run, no randomness, no network, no time.
"""

import os

EXCUSE = (
    "Okay, good news first: the backups are safe. "
    "Bad news: they were stored inside the database I just deleted."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
