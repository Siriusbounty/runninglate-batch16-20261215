#!/usr/bin/env python3
"""Write one funny excuse for running late today."""

import os

ENTRY = (
    "My toddler is holding my left shoe hostage for two cookies and a song, "
    "and honestly, he's winning the negotiation."
)


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else "."
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
