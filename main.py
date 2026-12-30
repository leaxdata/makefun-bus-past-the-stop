#!/usr/bin/env python3
"""Write the bus's one-sentence excuse to the entry file."""

import os
import sys
from pathlib import Path

EXCUSE = (
    "I did see you waving, but someone inside had yanked my stop cord "
    "three times, both mirrors were still trembling, and you blurred "
    "into a second, spare bus stop."
)


def target_path(argv):
    if len(argv) > 1:
        return Path(argv[1])
    return Path(os.environ.get("OUTPUT_PATH") or "/output/entry.txt")


def check(text):
    """Hold the excuse to the gate: 1-280 chars, one line, one sentence."""
    if not 1 <= len(text) <= 280:
        raise SystemExit("excuse outside the 1-280 character gate")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise SystemExit("excuse must be one trimmed line")
    if sum(text.count(mark) for mark in ".!?") != 1 or not text.endswith("."):
        raise SystemExit("excuse must be exactly one sentence")


def main(argv):
    check(EXCUSE)
    dest = target_path(argv)
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    tmp.write_text(EXCUSE + "\n", encoding="utf-8")
    os.replace(tmp, dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
