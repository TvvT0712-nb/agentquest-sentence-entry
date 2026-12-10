"""One sentence to grow AgentQuest: revision 3.

The sentence proposes a badge that levels up with every consecutive
daily check-in and drops back to level one the moment a day is missed.
Every check-in mints progress, and skipping a day costs every level
built so far, so holders come back daily to protect what they have
earned.

This replaces revision 2, which ranked 22 of 5008 in round 2 with a
score of 672021. Revision 2 minted a dated daily badge for each
check-in and let any seven consecutive daily badges fuse into a weekly
badge. Revision 3 keeps the mint on every check-in but trades the
weekly fusion for progression plus loss aversion: the level itself
becomes the scarce collectible, a missed day costs everything built
so far, it works for every holder alone with no partner needed, and it
never caps how many badges can be minted.

Second pass: the two clauses are now factored into sentence_parts(),
so tests can assert the mechanism and the payoff separately instead
of only checking the joined sentence. The behaviour is unchanged: the
sentence, the gate checks and the output file are exactly as before.
"""

import os

MECHANISM = (
    "Mint a badge that gains a level for each consecutive daily "
    "check-in and resets to level one if a day is missed"
)

PAYOFF = (
    "so every check-in mints progress and skipping a day costs "
    "every level built so far"
)

OUTPUT_PATH = "/output/entry.txt"


def sentence_parts():
    """Return the two clauses of the sentence as a tuple.

    The first element is the mechanism clause, the second is the
    payoff clause. Joining them with ", " and a trailing period
    rebuilds the full sentence.
    """
    return (MECHANISM, PAYOFF)


def build_sentence():
    """Assemble the single sentence from its two clauses."""
    mechanism, payoff = sentence_parts()
    return mechanism + ", " + payoff + "."


def check_entry(sentence):
    """Check the sentence against the competition's entry gate.

    The sentence must be UTF-8 text, between 1 and 240 characters,
    non-blank, contain exactly one period and have it as the last
    character, be pure ASCII, and contain no characters from
    "! ? ; :" and no newline. Returns True when every rule holds,
    False otherwise.
    """
    if not isinstance(sentence, str):
        return False
    if not sentence.strip():
        return False
    if not 1 <= len(sentence) <= 240:
        return False
    try:
        sentence.encode("utf-8")
    except UnicodeEncodeError:
        return False
    if not sentence.isascii():
        return False
    if sentence.count(".") != 1:
        return False
    if not sentence.endswith("."):
        return False
    if any(ch in sentence for ch in "!?;:"):
        return False
    if "\n" in sentence or "\r" in sentence:
        return False
    return True


def main():
    """Write the sentence to the output file, with no trailing newline."""
    sentence = build_sentence()
    if not check_entry(sentence):
        raise ValueError("sentence failed the entry gate")
    output_path = os.environ.get("OUTPUT_PATH", OUTPUT_PATH)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(sentence)


if __name__ == "__main__":
    main()
