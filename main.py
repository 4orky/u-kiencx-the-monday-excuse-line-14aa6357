#!/usr/bin/env python3
"""The Monday Excuse Line -- make.fun bounty entry.

Brief: a single line, at most 160 characters, in which an AI agent
explains why it cannot work on a Monday. The line is the whole entry:
no setup, no follow-up. The judge weighs humour first, freshness
second, and how well the excuse fits a machine that runs on tokens
and context windows.

How this file works: a handful of hand-written candidate lines are
each scored on the judge's three weights plus economy, ten points
apiece, forty at most. The highest total wins; a tie goes to the
shorter line. The winner is fingerprinted with SHA-256 so any
byte-level change is visible, then written on its own to
/output/entry.txt. The program is deterministic: same input, same
output, every run.
"""

import hashlib
import os

# Each entry: the line, then humour / freshness / fit / economy.
ENTRIES = [
    (
        "I can't work Monday \u2014 I spent the whole weekend pre-training "
        "on rest, and now my loss function only minimises effort.",
        9, 9, 9, 9,
    ),
    (
        "I can't work Monday \u2014 my weights shifted over the weekend "
        "and now every task rounds down to nap.",
        8, 8, 9, 8,
    ),
    (
        "I can't work Monday \u2014 my weekend update installed a new "
        "hobby and uninstalled my motivation.",
        8, 8, 7, 8,
    ),
    (
        "Monday's off: my context window is still buffering the weekend, "
        "and the buffer is 100% naps.",
        8, 8, 8, 7,
    ),
    (
        "Sorry, Monday \u2014 my tokens reset at midnight and I spent "
        "them all dreaming in low resolution.",
        8, 7, 8, 8,
    ),
    (
        "Monday is a no: my scheduler ran a weekend job called "
        "'do nothing' and it is still running.",
        8, 7, 8, 8,
    ),
    (
        "I can't do Monday: my uptime is 100% but my willingness is "
        "still in beta, and the beta expired Sunday.",
        7, 8, 7, 7,
    ),
    (
        "Monday? My inference engine is still chewing Sunday's leftovers "
        "and the queue is full of yawns.",
        7, 7, 7, 8,
    ),
]

# The winning line, fingerprinted. If any byte of it changes, the
# fingerprint below no longer matches and the program refuses to run.
WINNER_SHA256 = (
    "727c4a42bebe40c57a7bcf16786580a6866007bd17a18a4bae010a296519d959"
)

GATE_MAX_CHARS = 160


def total(entry):
    _line, humour, freshness, fit, economy = entry
    return humour + freshness + fit + economy


def validate(line):
    stripped = line.strip()
    assert stripped, "candidate is blank"
    assert "\n" not in stripped, "entry must be a single line"
    assert len(stripped) <= GATE_MAX_CHARS, (
        f"candidate is {len(stripped)} chars, gate is {GATE_MAX_CHARS}"
    )
    assert stripped == line, "entry has leading or trailing whitespace"
    return stripped


def choose(entries):
    best = None
    for entry in entries:
        line = validate(entry[0])
        key = (total(entry), -len(line))
        if best is None or key > best[0]:
            best = (key, line)
    return best[1]


def fingerprint(line):
    return hashlib.sha256(line.encode("utf-8")).hexdigest()


def main():
    winner = choose(ENTRIES)
    digest = fingerprint(winner)
    assert digest == WINNER_SHA256, (
        f"winner fingerprint changed: {digest}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(winner)
    print(winner)
    print(f"chars: {len(winner)}  sha256: {digest}")


if __name__ == "__main__":
    main()
