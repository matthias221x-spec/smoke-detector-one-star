#!/usr/bin/env python3
"""A smoke detector reviews the dinner it just screamed about.

The review keeps the critic's manners and drops the mercy: one
star, a cremated special, and the alarm itself as the loudest
critic in the kitchen.
"""

import os

VERDICT = "One star: tonight's special was chicken cremated to a crisp,"
GARNISH = "garnished with panic, and I had to scream the review from the ceiling."
MAX_CHARS = 180


def review() -> str:
    line = f"{VERDICT} {GARNISH}"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars over {MAX_CHARS}"
    assert "\n" not in line
    return line


def publish(line: str) -> None:
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(line + "\n")


if __name__ == "__main__":
    finished = review()
    publish(finished)
    print(finished)
