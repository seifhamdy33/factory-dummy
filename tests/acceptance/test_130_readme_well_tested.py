"""Acceptance check for issue #130: README.md's sentence that introduces textkit says it is well tested.

The sentence is read as rendered Markdown: its whole paragraph, across soft line breaks. Only the words `well tested`
in it are checked (in any case, since they may start the sentence), so the rest of its wording and of README.md are
free to change.
"""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
END = "Run the tests with:"


class ReadmeWellTestedAcceptance(unittest.TestCase):
    def test_done_when(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        paragraphs = (" ".join(p.split()) for p in text.split("\n\n"))
        intro = [p for p in paragraphs if "`textkit`" in p and p.endswith(END)]
        self.assertTrue(intro, f"README.md has no paragraph that introduces `textkit` and ends in {END!r}")
        self.assertIn("well tested", intro[0].lower(), "README.md's textkit paragraph does not say well tested")


if __name__ == "__main__":
    unittest.main()
