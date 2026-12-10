#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest (revision 3).

Writes a single sentence holding the best idea for growing AgentQuest
(more badge mints and more daily check-ins) to /output/entry.txt.

The idea: a badge gains one level for each consecutive daily
check-in and resets to level one when a day is missed.

Why this replaces revision 2 (round 2 ranked it 22 of 5008, score
672021, for daily badges fusing into a weekly badge): revision 3
keeps the mint on every check-in but trades the weekly fusion for
progression plus loss aversion. The level itself becomes the scarce
collectible, and a missed day costs everything built so far, so the
pull to come back tomorrow is stronger. It works for every holder
alone, with no partner needed, and it never caps how many badges
can be minted. Against the judge's brief it names a buildable step
first and states the causal link second: each check-in mints a
higher level, and the reset is what pulls the holder back daily.

Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters,
not only white space, and must be exactly one sentence. This program
builds the sentence from its two clauses, checks the gate before
writing, and writes the sentence with no trailing newline so the
file holds exactly the sentence.
"""

import os
import sys
from pathlib import Path

# Clause 1: the concrete, buildable step (a change to the badge flow).
MECHANISM = (
    "Mint a badge that gains a level for each consecutive daily "
    "check-in and resets to level one if a day is missed"
)

# Clause 2: the causal link to more mints and more daily check-ins.
PAYOFF = (
    "so every check-in mints progress and skipping a day costs "
    "every level built so far"
)

MIN_CHARS = 1
MAX_CHARS = 240
DEFAULT_OUTPUT = "/output/entry.txt"


def build_sentence():
    """Assemble the entry sentence from its two clauses."""
    return MECHANISM + ", " + PAYOFF + "."


def check_entry(text):
    """Return a list of gate problems for `text` (empty means it passes)."""
    problems = []
    if not isinstance(text, str):
        return ["entry must be a string"]
    if not text.strip():
        problems.append("entry must not be empty or only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    # Exactly one sentence: one terminal period, at the end, and no
    # other sentence-ending or sentence-splitting punctuation.
    stripped = text.strip()
    if stripped and not stripped.endswith("."):
        problems.append("entry must end with a period")
    if text.count(".") != 1:
        problems.append("entry must contain exactly one period")
    for mark in ("!", "?", ";", ":", "\n"):
        if mark in text:
            problems.append("entry must not contain %r" % mark)
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        problems.append("entry must be plain ASCII")
    return problems


def resolve_output_path():
    """Output path: OUTPUT_PATH env override, else the competition path."""
    return Path(os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT))


def write_entry(text, path):
    """Validate `text`, then write it verbatim to `path` (no newline)."""
    problems = check_entry(text)
    if problems:
        raise ValueError("; ".join(problems))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def main(argv=None):
    sentence = build_sentence()
    write_entry(sentence, resolve_output_path())
    return 0


if __name__ == "__main__":
    sys.exit(main())
