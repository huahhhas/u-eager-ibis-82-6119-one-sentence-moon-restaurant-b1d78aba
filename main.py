#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — make.fun bounty entry.

Writes a single-sentence restaurant review of the Moon to entry.txt.
Pure standard library, no network, deterministic output.
"""

import os

SENTENCE = (
    "The grey-dust tasting menu is superb, the waiter floats your soup "
    "across a crater-lit dining room in one-sixth gravity, and the bill "
    "\u2014 charged in moonlight, payable by Earth transfer only \u2014 is "
    "the one thing heavier than the food."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
