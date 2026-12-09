#!/usr/bin/env python3
"""A dog's one-line Yelp review of the vacuum cleaner.

Deterministic: writes a single constant string to /output/entry.txt.
No network, no randomness, no wall-clock dependence, stdlib only.
"""

import os

REVIEW = (
    "The vacuum screamed, ate my ball, and chased me under the "
    "couch. Five stars \u2014 best game of tag ever, and it never once "
    "stole my snacks."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
