#!/usr/bin/env python3
"""Write the BTC Tomorrow price-call entry to /output/entry.txt."""

import os

ENTRY = (
    "Tomorrow BTC pushes through the $48,767 December 7 high to $50,200 as "
    "short covering accelerates above that level and pulls momentum buyers "
    "back in. The call is dead on any hourly close below $45,868, "
    "yesterday's low."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 400, "entry must be 1-400 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
