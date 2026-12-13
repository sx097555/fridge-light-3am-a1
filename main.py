#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. — one-line entry.

The fridge light testifies: a specific leftover (cold garlic noodles),
the excuse whispered in the moment, the cat blamed at breakfast, and
a last clause that gives the eater away.
"""

import os

LINE = (
    "You stood in my light eating cold garlic noodles at 3 a.m., "
    "said 'sleepwalking doesn't count,' and will blame the cat at "
    "breakfast — cats don't use chopsticks."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 160, f"entry is {len(LINE)} chars, limit is 160"
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
