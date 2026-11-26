#!/usr/bin/env python3
"""Tests for the two-sentence horror entry."""

import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import STORY, count_sentences, validate  # noqa: E402


class TestStory(unittest.TestCase):
    def test_exactly_two_sentences(self):
        self.assertEqual(count_sentences(STORY), 2)

    def test_max_400_chars(self):
        self.assertLessEqual(len(STORY), 400)
        self.assertGreater(len(STORY), 0)

    def test_non_empty_and_no_extra_whitespace(self):
        self.assertEqual(STORY, STORY.strip())
        self.assertTrue(STORY.strip())

    def test_validate_passes(self):
        self.assertTrue(validate(STORY))

    def test_program_writes_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, OUTPUT_DIR=tmp)
            result = subprocess.run(
                [sys.executable, "main.py"],
                cwd=os.path.dirname(os.path.abspath(__file__)),
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as f:
                written = f.read()
            self.assertEqual(written, STORY)
            self.assertEqual(count_sentences(written), 2)
            self.assertLessEqual(len(written), 400)


if __name__ == "__main__":
    unittest.main()
