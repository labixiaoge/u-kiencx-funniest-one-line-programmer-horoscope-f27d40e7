#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope -- program/v1 entry.

Writes one one-line programmer horoscope to /output/entry.txt.
Deterministic: fixed text, no randomness, no clock, no network,
no environment reads (except an optional ENTRY_OUTPUT override
used only for local testing; the grader runs the default path).
"""

import os

LINE = (
    "Jupiter enters your on-call rotation this week: your pager will stay "
    "silent for seven straight days, which is how you'll know the "
    "monitoring went down first."
)


def main() -> None:
    # Gate guard: the sealed scorer only accepts 1-159 characters.
    if not 1 <= len(LINE) <= 159:
        raise SystemExit("entry must be 1-159 characters, got %d" % len(LINE))
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
