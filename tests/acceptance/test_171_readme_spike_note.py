"""Acceptance check for issue #171: README.md has the reworded spike note as a line of its own.

Only that line's presence is checked, as the issue asks. That the old line is gone and nothing else in README.md changes
is checked on the PR's diff (see the spec), not here, so other README edits don't break this test.
"""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NEW = "Spike note: this line belongs to a conflict check."


class ReadmeSpikeNoteAcceptance(unittest.TestCase):
    def test_readme_has_the_reworded_spike_note(self):
        lines = (ROOT / "README.md").read_text(encoding="utf-8").splitlines()
        self.assertIn(NEW, lines, "README.md does not have the reworded spike note line")


if __name__ == "__main__":
    unittest.main()
