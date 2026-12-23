#!/usr/bin/env python3
"""One Word for Your Wi-Fi Speed Right Now.

Writes the entry to /output/entry.txt: one unforgettable word for the
writer's Wi-Fi speed right now, plus a punchy note of at most eight words.

The entry: Amish. Even the Amish download faster.
"""

import os

ENTRY = "Amish. Even the Amish download faster."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
