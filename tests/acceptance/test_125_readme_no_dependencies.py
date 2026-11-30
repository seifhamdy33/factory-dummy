"""Acceptance check for issue #125: README.md's textkit line says the package has no dependencies.

The line must read exactly as the issue gives it, in place of the old one. Only that line is checked, so later README
edits elsewhere don't break this test. That nothing else in README.md changes is checked once, on the PR's diff (see
the spec in the issue).
"""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OLD = "`textkit` is a tiny text-helper package. Run the tests with:"
NEW = "`textkit` is a tiny text-helper package with no dependencies. Run the tests with:"


class ReadmeNoDependenciesAcceptance(unittest.TestCase):
    def test_done_when(self):
        lines = (ROOT / "README.md").read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines.count(NEW), 1, "README.md does not have the new textkit line exactly once")
        self.assertNotIn(OLD, lines, "README.md still has the old textkit line")


if __name__ == "__main__":
    unittest.main()
