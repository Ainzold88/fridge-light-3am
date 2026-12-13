#!/usr/bin/env python3
"""Entry for the make.fun bounty 'Your Fridge Light Saw Everything at 3 A.M.'.

Writes one line, spoken by the fridge light, to /output/entry.txt.
The light has watched this kitchen all night — it never blinks, it just glows.
"""

import os

ENTRY = (
    "I saw it all: the 3 a.m. cake heist, the milk carton's alibi — "
    "'it was already open,' he mumbled, and the dog got blamed at breakfast. "
    "I just glow."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
