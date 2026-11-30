"""Acceptance check for issue #126: README.md's textkit line says the package is for plain text.

Only that line is checked. "Nothing else in README.md changes" is checked on the PR's diff (see the spec), not here,
so later README edits elsewhere don't break this test.
"""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OLD = "`textkit` is a tiny text-helper package. Run the tests with:"
NEW = "`textkit` is a tiny helper package for plain text. Run the tests with:"


class ReadmePlainTextAcceptance(unittest.TestCase):
    def test_done_when(self):
        lines = (ROOT / "README.md").read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines.count(NEW), 1, "README.md does not have the new textkit line exactly once")
        self.assertNotIn(OLD, lines, "README.md still has the old textkit line")


if __name__ == "__main__":
    unittest.main()
