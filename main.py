#!/usr/bin/env python3
"""The Router's Alibi: one funny line, the excuse a WiFi router gives for
dropping the connection at the worst possible moment."""

import os

LINE = "You bragged to the whole meeting that I never drop, so I dropped \u2014 someone had to keep you honest."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
