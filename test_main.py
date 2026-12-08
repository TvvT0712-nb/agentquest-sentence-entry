"""Tests for the AgentQuest one-sentence entry (main.py).

Gate (from competition.yaml / RULES.txt): /output/entry.txt must be UTF-8
text of 1 to 240 characters, not only white space. Only a valid entry goes
before the judge; an invalid one scores 0 and takes no prize.
"""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import main


class TestSentenceValidity(unittest.TestCase):
    def test_sentence_is_a_string(self):
        self.assertIsInstance(main.SENTENCE, str)

    def test_sentence_length_within_gate(self):
        # Gate: 1 to 240 characters.
        self.assertGreaterEqual(len(main.SENTENCE), 1)
        self.assertLessEqual(len(main.SENTENCE), 240)

    def test_sentence_not_whitespace_only(self):
        self.assertTrue(main.SENTENCE.strip())

    def test_sentence_is_exactly_one_sentence(self):
        # One sentence: exactly one terminal period, at the end, and no
        # other sentence-ending punctuation that would split it into two.
        text = main.SENTENCE.strip()
        self.assertTrue(text.endswith("."))
        self.assertEqual(text.count("."), 1)
        self.assertNotIn("!", text)
        self.assertNotIn("?", text)
        self.assertNotIn(";", text)
        self.assertNotIn(":", text)
        self.assertNotIn("\n", text)

    def test_sentence_is_ascii_plain_language(self):
        # Plain language, no jargon/hype markers, ASCII so char count == byte count.
        main.SENTENCE.encode("ascii")
        for hype in ("revolutionary", "amazing", "incredible", "best ever",
                     "game-changing", "unlock", "supercharge"):
            self.assertNotIn(hype, main.SENTENCE.lower())

    def test_sentence_names_the_mechanism(self):
        # Must name a concrete step tied to the check-in / badge loop.
        lowered = main.SENTENCE.lower()
        self.assertIn("streak freeze", lowered)
        self.assertIn("check", lowered)
        self.assertIn("badge", lowered)

    def test_sentence_states_the_causal_link(self):
        # Must say how the step brings more check-ins / mints.
        lowered = main.SENTENCE.lower()
        self.assertIn("keep checking in", lowered)
        self.assertIn("mint", lowered)
        self.assertIn("never wipes", lowered)


class TestValidateSentence(unittest.TestCase):
    def test_valid_sentence_passes(self):
        self.assertTrue(main.validate_sentence("A short idea."))

    def test_empty_rejected(self):
        with self.assertRaises(ValueError):
            main.validate_sentence("")

    def test_whitespace_only_rejected(self):
        with self.assertRaises(ValueError):
            main.validate_sentence("   \n\t  ")

    def test_too_long_rejected(self):
        with self.assertRaises(ValueError):
            main.validate_sentence("x" * 241)

    def test_boundary_240_accepted(self):
        self.assertTrue(main.validate_sentence("x" * 239 + "."))

    def test_boundary_1_accepted(self):
        self.assertTrue(main.validate_sentence("x"))

    def test_non_string_rejected(self):
        with self.assertRaises(ValueError):
            main.validate_sentence(None)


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
            entry = self._run_main(tmp)
            self.assertTrue(entry.exists())

    def test_output_matches_sentence_exactly(self):
        with tempfile.TemporaryDirectory() as tmp:
            entry = self._run_main(tmp)
            content = entry.read_text(encoding="utf-8")
            self.assertEqual(content, main.SENTENCE)

    def test_output_passes_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            entry = self._run_main(tmp)
            content = entry.read_text(encoding="utf-8")
            self.assertTrue(main.validate_sentence(content))

    def test_output_is_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = self._run_main(tmp).read_bytes()
            second = self._run_main(tmp).read_bytes()
            self.assertEqual(first, second)

    def test_creates_parent_directories(self):
        with tempfile.TemporaryDirectory() as tmp:
            nested = Path(tmp) / "deep" / "nested"
            entry = self._run_main(nested)
            self.assertTrue(entry.exists())

    def test_no_trailing_newline_inflation(self):
        # The file must contain exactly the sentence; no extra bytes that
        # could push a near-limit entry over the gate.
        with tempfile.TemporaryDirectory() as tmp:
            entry = self._run_main(tmp)
            raw = entry.read_bytes()
            self.assertEqual(raw, main.SENTENCE.encode("utf-8"))


if __name__ == "__main__":
    unittest.main()
