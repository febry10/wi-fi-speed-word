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
    # Write atomically via a temp file in the same directory, so an
    # interrupted run can never leave a partial entry behind.
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.replace(tmp_path, OUTPUT_PATH)
    # Read back and verify the file holds exactly the entry text.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise RuntimeError("entry.txt does not match ENTRY after write")


if __name__ == "__main__":
    main()
