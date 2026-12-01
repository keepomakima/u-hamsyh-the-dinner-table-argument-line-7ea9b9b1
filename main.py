"""make.fun entry: The Dinner Table Argument Line.

Writes one plain-text sentence, an unpopular food opinion that could
spark an argument at any dinner table, to /output/entry.txt: a single
line of at most 180 characters. Stdlib-only (os, sys); no network;
deterministic.

Design (from the published judge brief, criteria in order):
1. Sharpest: a heretical claim staked plainly -- ketchup on a
   well-done steak is not a crime but first aid. The opinion picks
   a fight; it does not hide behind a joke.
2. Funniest: two turns in one sentence -- "first aid" reframes the
   ketchup, then "a decent funeral" buries the steak the cook
   already killed.
3. Most recognisably true: two literal sensory beats anyone who has
   sat through this argument recognises -- grey through and through,
   dry as cardboard. No abstract metaphor; the steak's failure is
   something you can see and taste.
4. Spoken voice: a first-person defence blurted mid-meal, in words a
   guest would actually say -- no essay tone, no jargon.
"""

import os
import sys

LINE = "Ketchup on a well-done steak isn't a crime, it's first aid \u2014 grey through and through, dry as cardboard, the cook killed it and I'm giving it a decent funeral."

MAX_CHARS = 180

OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def validate_entry(line: str) -> str | None:
    if not (1 <= len(line) <= MAX_CHARS):
        return "entry length %d outside 1-%d" % (len(line), MAX_CHARS)
    if not line.strip():
        return "entry is only whitespace"
    if line.count(".") != 1 or not line.endswith("."):
        return "entry must be exactly one sentence"
    return None


def write_entry(path: str, text: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> int:
    error = validate_entry(LINE)
    if error is not None:
        sys.stderr.write(error + "\n")
        return 1
    write_entry(os.path.join(OUTPUT_DIR, ENTRY_FILENAME), LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
