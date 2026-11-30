"""Acceptance check for issue #129: README.md's sentence that introduces textkit says it is pure Python.

The sentence is read as rendered Markdown: from the start of its paragraph to `Run the tests with:`, across soft line
breaks. Only the words `pure Python` in it are checked, so the rest of its wording and of README.md are free to change.
"""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
END = "Run the tests with:"


class ReadmePurePythonAcceptance(unittest.TestCase):
    def test_done_when(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        paragraphs = (" ".join(p.split()) for p in text.split("\n\n"))
        intro = [p for p in paragraphs if "`textkit`" in p and p.endswith(END)]
        self.assertTrue(intro, f"README.md has no paragraph that introduces `textkit` and ends in {END!r}")
        self.assertIn("pure Python", intro[0], "README.md's textkit sentence does not say pure Python")


if __name__ == "__main__":
    unittest.main()
