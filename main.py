#!/usr/bin/env python3
"""Worst advice ever actually followed.

One line: the advice and what it cost, in the
same breath. Confidence advice is the kind
people follow at 2 AM, and the disaster should
be specific -- a landlord, a poem, a flat to
find -- rather than a stock slogan about
following your passion.
"""

import os

LIMIT = 140  # gate cap for this bounty
CONFESSION = (
    "I followed 'just be confident and send it' at 2 AM;",
    "the landlord now has my poetry and I have a new",
    "flat to find.",
)


def text():
    line = " ".join(CONFESSION)
    assert len(line) <= LIMIT
    return line


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
