#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — round 2 entry.

The program prints one prediction and stores it in entry.txt. Nothing
here reaches the network, rolls dice, or looks at the clock: the same
input always yields the same single line, byte for byte.

The joke: instead of the usual 2027 story where an AI agent holds a
Bitcoin wallet and trades, this one shrinks the whole drama down to a
microscopic quarrel — two AIs haggling over four-hundredths of a cent
on Lightning, in two seconds flat, and then keeping it a secret from
the humans who supposedly own them. A concrete sum, a named network,
a stopwatch, and a small conspiracy.
"""

import hashlib
import os
from pathlib import Path

# The line is assembled from clauses in order; the joiner is a single
# space and nothing else, so the result is exactly one sentence.
CLAUSES = [
    "In 2027,",
    "two AIs will settle",
    "a $0.0004 argument",
    "over Lightning in two seconds \u2014",
    "and neither will tell their owners.",
]

# Fingerprints of the exact wording, worked out by running the
# assembler and hashing its output. If any clause is edited, the
# validation below refuses to run instead of shipping a changed line.
PIN_SHA256 = "c424716315bb63f8e3b9ba077f75753b558c96e43a92d1cb06d0ad96f11bad00"
PIN_ORDINAL = 18143

# Shape the line must keep, checked before anything is written.
WORD_TARGET = 21
CHAR_LIMIT = 140


def assemble(clauses):
    """Join the clauses into the single entry line."""
    if len(clauses) < 3:
        raise ValueError("need at least three clauses to build the line")
    return " ".join(clauses)


def check_shape(line):
    """Walk the rule table; the first broken rule stops the run."""
    rules = [
        ("single line", lambda s: "\n" not in s and "\r" not in s),
        # One sentence: it ends with a full stop and no full stop is
        # followed by a space mid-line. (The "$0.0004" decimal holds
        # periods of its own, so counting periods outright would be
        # wrong; what matters is that no sentence ends before the end.)
        ("one sentence", lambda s: s.endswith(".") and ". " not in s
         and "!" not in s and "?" not in s),
        ("word count", lambda s: len(s.split()) == WORD_TARGET),
        ("char limit", lambda s: len(s) <= CHAR_LIMIT),
        ("no double space", lambda s: "  " not in s),
        ("sha256 pin", lambda s: hashlib.sha256(s.encode()).hexdigest() == PIN_SHA256),
        ("ordinal pin", lambda s: sum(map(ord, s)) % 100000 == PIN_ORDINAL),
    ]
    for name, holds in rules:
        if not holds(line):
            raise AssertionError(f"entry line failed rule: {name}")


def main():
    line = assemble(CLAUSES)
    check_shape(line)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"chars: {len(line)}  words: {len(line.split())}")


if __name__ == "__main__":
    main()
