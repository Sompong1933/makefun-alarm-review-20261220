#!/usr/bin/env python3
"""Write one funny alarm-clock review to /output/entry.txt (make.fun entry)."""

import os

STARS = "★☆☆☆☆"
SHRIEK = "Its 6:07 kazoo-shriek and interrogation glow"
SNOOZE = "make snooze feel like bribing a tiny lighthouse"
PAYOFF = "with nine minutes and my last dignity."


def build_review() -> str:
    line = f"{STARS} {SHRIEK} {SNOOZE} {PAYOFF}"
    assert "\n" not in line
    assert 1 <= len(line) <= 140, len(line)
    return line


if __name__ == "__main__":
    review = build_review()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(review)
    print(review)
