"""Tests for the AgentQuest one-sentence entry, revision 3 (main.py)."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import main


class TestSentence(unittest.TestCase):
    def test_sentence_is_deterministic(self):
        self.assertEqual(main.build_sentence(), main.build_sentence())

    def test_sentence_is_exactly_the_two_clauses(self):
        expected = main.MECHANISM + ", " + main.PAYOFF + "."
        self.assertEqual(main.build_sentence(), expected)

    def test_sentence_is_a_string(self):
        self.assertIsInstance(main.build_sentence(), str)

    def test_sentence_length_within_gate(self):
        sentence = main.build_sentence()
        self.assertGreaterEqual(len(sentence), 1)
        self.assertLessEqual(len(sentence), 240)

    def test_sentence_not_whitespace_only(self):
        self.assertTrue(main.build_sentence().strip())

    def test_sentence_is_exactly_one_sentence(self):
        text = main.build_sentence().strip()
        self.assertTrue(text.endswith("."))
        self.assertEqual(text.count("."), 1)
        for mark in ("!", "?", ";", ":", "\n"):
            self.assertNotIn(mark, text)

    def test_sentence_is_ascii_plain_language(self):
        sentence = main.build_sentence()
        sentence.encode("ascii")
        for hype in ("revolutionary", "amazing", "incredible", "best ever",
                     "game-changing", "unlock", "supercharge", "freeze"):
            self.assertNotIn(hype, sentence.lower())

    def test_sentence_names_the_mechanism(self):
        # A concrete step tied to the badge / check-in loop.
        lowered = main.build_sentence().lower()
        self.assertIn("level", lowered)
        self.assertIn("resets", lowered)
        self.assertIn("check-in", lowered)

    def test_sentence_states_the_causal_link(self):
        # Says how the step brings more mints and more check-ins.
        lowered = main.build_sentence().lower()
        self.assertIn("mints progress", lowered)
        self.assertIn("costs every level built so far", lowered)

    def test_no_gate_problems(self):
        self.assertEqual(main.check_entry(main.build_sentence()), [])


class TestCheckEntry(unittest.TestCase):
    def test_valid_sentence_passes(self):
        self.assertEqual(main.check_entry("A short idea."), [])

    def test_empty_rejected(self):
        self.assertTrue(main.check_entry(""))

    def test_whitespace_only_rejected(self):
        self.assertTrue(main.check_entry("   \n\t  "))

    def test_too_long_rejected(self):
        self.assertTrue(main.check_entry("x" * 241))

    def test_boundary_240_accepted(self):
        self.assertEqual(main.check_entry("x" * 239 + "."), [])

    def test_single_char_rejected_for_missing_period(self):
        # Gate allows 1 char, but this entry must be one sentence, so a
        # bare character with no terminal period is rejected by design.
        problems = main.check_entry("x")
        self.assertIn("entry must end with a period", problems)

    def test_two_sentences_rejected(self):
        self.assertTrue(main.check_entry("One idea. Two ideas."))

    def test_non_string_rejected(self):
        self.assertTrue(main.check_entry(None))

    def test_non_ascii_rejected(self):
        self.assertTrue(main.check_entry("Café idea."))


class TestProgramOutput(unittest.TestCase):
    def _run_main(self, out_dir):
        env = dict(os.environ)
        env["OUTPUT_PATH"] = str(Path(out_dir) / "entry.txt")
        result = subprocess.run(
            [sys.executable, str(HERE / "main.py")],
            env=env, capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        return Path(out_dir) / "entry.txt"

    def test_writes_entry_txt(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue(self._run_main(tmp).exists())

    def test_output_matches_sentence_exactly(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = self._run_main(tmp)
            self.assertEqual(out.read_text(encoding="utf-8"), main.build_sentence())

    def test_second_run_is_identical(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = self._run_main(tmp).read_bytes()
            second = self._run_main(tmp).read_bytes()
            self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
