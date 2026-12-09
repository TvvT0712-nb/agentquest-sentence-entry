#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest (revision 2).

Writes a single sentence holding the best idea for growing AgentQuest
(more badge mints and more daily check-ins) to /output/entry.txt.

The idea: mint a badge for every single check-in, and let a run of
seven consecutive daily badges fuse into a weekly badge.

Why this beats the round-1 idea (a streak freeze earned at day 7):
a freeze only protects holders who already survived a week, creates
no new mint by itself, and pays off only after the hardest part of
the loop is already done. A dated daily badge flips that around:
every check-in mints something on day 1, so mints grow with
check-ins by definition, and the weekly fusion gives every holder a
daily reason to come back and complete the set. One idea, carried
through: daily badge -> weekly badge -> daily return.

Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters,
not only white space. This program builds the sentence from its two
clauses, checks the gate before writing, and writes the sentence
with no trailing newline so the file holds exactly the sentence.
"""

import os
import sys
from pathlib import Path

# Clause 1: the concrete, buildable step (a change to the badge flow).
MECHANISM = (
    "Mint a dated daily badge for every check-in and let any seven "
    "consecutive daily badges fuse into a weekly badge"
)

# Clause 2: the causal link to more mints and more daily check-ins.
PAYOFF = (
    "so each day's check-in mints something and holders return "
    "daily to complete the set"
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
