"""Acceptance check for issue #87: README.md's opening sentence (line 3) says the repo also tests slices.

Only line 3 is checked, and only for the word "slices", so any rewording of that sentence still passes and later
README edits elsewhere don't break this test.
"""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class ReadmeSlicesAcceptance(unittest.TestCase):
    def test_done_when(self):
        lines = (ROOT / "README.md").read_text(encoding="utf-8").splitlines()
        self.assertGreaterEqual(len(lines), 3, "README.md has fewer than 3 lines")
        self.assertIn("slices", lines[2], "line 3 of README.md (the opening sentence) does not mention slices")


if __name__ == "__main__":
    unittest.main()
