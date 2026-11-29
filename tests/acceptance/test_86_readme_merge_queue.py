"""Acceptance check for issue #86: the opening sentence of README.md says the repo also tests the merge queue.

Per the agreed spec, this checks only that line 3 of README.md (the opening sentence) contains the words
"merge queue", so other wording changes to that same sentence still pass.
"""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class ReadmeMergeQueueAcceptance(unittest.TestCase):
    def test_done_when(self):
        lines = (ROOT / "README.md").read_text(encoding="utf-8").splitlines()
        self.assertGreaterEqual(len(lines), 3, "README.md has fewer than 3 lines")
        self.assertIn("merge queue", lines[2].lower(), "line 3 of README.md does not mention the merge queue")


if __name__ == "__main__":
    unittest.main()
