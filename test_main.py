"""Tests for the AgentQuest revision 3 sentence entry."""

import os
import tempfile
import unittest
from unittest import mock

import main

HYPE_WORDS = (
    "revolutionary",
    "amazing",
    "incredible",
    "ultimate",
    "game-changing",
    "mind-blowing",
    "unbelievable",
    "guaranteed",
    "secret",
    "best ever",
)

EXPECTED_SENTENCE = (
    "Mint a badge that gains a level for each consecutive daily "
    "check-in and resets to level one if a day is missed, so every "
    "check-in mints progress and skipping a day costs every level "
    "built so far."
)


class SentenceContentTests(unittest.TestCase):
    def test_sentence_is_deterministic(self):
        self.assertEqual(main.build_sentence(), main.build_sentence())

    def test_sentence_is_assembled_from_two_clauses(self):
        self.assertEqual(
            main.build_sentence(),
            main.MECHANISM + ", " + main.PAYOFF + ".",
        )

    def test_sentence_length_is_within_bounds(self):
        sentence = main.build_sentence()
        self.assertGreaterEqual(len(sentence), 1)
        self.assertLessEqual(len(sentence), 240)

    def test_sentence_is_exactly_one_sentence(self):
        sentence = main.build_sentence()
        self.assertEqual(sentence.count("."), 1)
        self.assertTrue(sentence.endswith("."))

    def test_sentence_is_ascii(self):
        self.assertTrue(main.build_sentence().isascii())

    def test_sentence_has_no_hype_words(self):
        sentence = main.build_sentence().lower()
        for word in HYPE_WORDS:
            self.assertNotIn(word, sentence)

    def test_mechanism_words_are_present(self):
        sentence = main.build_sentence()
        self.assertIn("level", sentence)
        self.assertIn("resets", sentence)
        self.assertIn("check-in", sentence)

    def test_causal_link_is_present(self):
        sentence = main.build_sentence()
        self.assertIn("mints progress", sentence)
        self.assertIn("costs every level built so far", sentence)

    def test_sentence_matches_expected_text(self):
        self.assertEqual(main.build_sentence(), EXPECTED_SENTENCE)

    def test_sentence_is_195_characters(self):
        self.assertEqual(len(main.build_sentence()), 195)


class SentencePartsTests(unittest.TestCase):
    def test_sentence_parts_returns_a_tuple_of_two_clauses(self):
        parts = main.sentence_parts()
        self.assertIsInstance(parts, tuple)
        self.assertEqual(len(parts), 2)

    def test_sentence_parts_match_the_module_constants(self):
        mechanism, payoff = main.sentence_parts()
        self.assertEqual(mechanism, main.MECHANISM)
        self.assertEqual(payoff, main.PAYOFF)

    def test_sentence_parts_join_back_to_the_sentence(self):
        mechanism, payoff = main.sentence_parts()
        self.assertEqual(
            mechanism + ", " + payoff + ".", main.build_sentence()
        )

    def test_sentence_parts_are_distinct_clauses(self):
        mechanism, payoff = main.sentence_parts()
        self.assertNotEqual(mechanism, payoff)
        self.assertIn("level", mechanism)
        self.assertIn("mints progress", payoff)


class CheckEntryTests(unittest.TestCase):
    def test_check_entry_accepts_the_sentence(self):
        self.assertTrue(main.check_entry(main.build_sentence()))

    def test_check_entry_rejects_empty_string(self):
        self.assertFalse(main.check_entry(""))

    def test_check_entry_rejects_whitespace_only(self):
        self.assertFalse(main.check_entry("   "))

    def test_check_entry_rejects_text_over_240_chars(self):
        self.assertFalse(main.check_entry("a" * 241))

    def test_check_entry_rejects_two_periods(self):
        self.assertFalse(main.check_entry("First part. Second part."))

    def test_check_entry_rejects_period_not_at_the_end(self):
        self.assertFalse(main.check_entry("Ends early. Then more words"))

    def test_check_entry_rejects_non_ascii(self):
        self.assertFalse(main.check_entry("A café badge."))

    def test_check_entry_rejects_exclamation_mark(self):
        self.assertFalse(main.check_entry("Mint a badge now!"))

    def test_check_entry_rejects_question_mark(self):
        self.assertFalse(main.check_entry("Want a badge?"))

    def test_check_entry_rejects_newline(self):
        self.assertFalse(main.check_entry("Mint a badge.\nGrow daily."))


class OutputFileTests(unittest.TestCase):
    def _run_main_to(self, path):
        with mock.patch.dict(os.environ, {"OUTPUT_PATH": path}):
            main.main()

    def test_main_writes_the_entry_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "entry.txt")
            self._run_main_to(target)
            self.assertTrue(os.path.exists(target))

    def test_output_matches_the_sentence(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "entry.txt")
            self._run_main_to(target)
            with open(target, "r", encoding="utf-8") as handle:
                self.assertEqual(handle.read(), main.build_sentence())

    def test_second_run_is_identical(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = os.path.join(tmp, "first.txt")
            second = os.path.join(tmp, "second.txt")
            self._run_main_to(first)
            self._run_main_to(second)
            with open(first, "rb") as handle:
                first_bytes = handle.read()
            with open(second, "rb") as handle:
                second_bytes = handle.read()
            self.assertEqual(first_bytes, second_bytes)

    def test_output_has_no_trailing_newline(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "entry.txt")
            self._run_main_to(target)
            with open(target, "rb") as handle:
                content = handle.read()
            self.assertFalse(content.endswith(b"\n"))
            self.assertEqual(len(content), 195)


if __name__ == "__main__":
    unittest.main()
