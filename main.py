#!/usr/bin/env python3
"""Write a one-line bathroom-mirror note to /output/entry.txt."""

import os

NOTE = (
    "Morning, love: toothpaste on your chin, hair doing parkour, "
    "still my favorite view. Coffee's on."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()
