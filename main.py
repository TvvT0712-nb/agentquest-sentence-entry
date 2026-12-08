#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence holding the best idea for growing AgentQuest
(more badge mints and more daily check-ins) to /output/entry.txt.

The idea: a streak freeze earned by checking in. AgentQuest's daily
check-in streak is wiped entirely when a holder misses one whole UTC
day, and the streak milestone badges (3/7/14/30 days) only mint while
the streak survives. A single missed day therefore ends both the
check-in habit and the milestone-badge pipeline for that holder. A
freeze earned at each 7-day streak, automatically covering the next
missed UTC day, removes the harshest failure in the loop and rewards
the exact behaviour the loop needs: holders keep checking in, earn
more freezes, and survive long enough to mint the 14- and 30-day
milestone badges instead of quitting after one slip.

Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters,
not only white space. This program validates the sentence before
writing it, and writes it with no trailing newline so the file holds
exactly the sentence.
"""

import os
from pathlib import Path

SENTENCE = (
    "Let holders earn a free streak freeze at every 7-day streak, "
    "automatically covering their next missed UTC day, so one slip never "
    "wipes their streak and more holders keep checking in to mint the "
    "14- and 30-day milestone badges."
)

MIN_CHARS = 1
MAX_CHARS = 240


def validate_sentence(text):
    """Return True if `text` passes the competition gate, else raise ValueError."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    return True


def main():
    validate_sentence(SENTENCE)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
