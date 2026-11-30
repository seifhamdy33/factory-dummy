"""Acceptance check for issue #138: README.md's paragraph about the mutation score says when it was recorded.

The paragraph is found by the words `mutation score` and read as rendered Markdown, across soft line breaks. Only the
words `in its first run` in it are checked (in any case), so the rest of it and of README.md are free to change.
"""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class ReadmeFirstRunAcceptance(unittest.TestCase):
    def test_done_when(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        paragraphs = (" ".join(p.split()).lower() for p in text.split("\n\n"))
        about = [p for p in paragraphs if "mutation score" in p]
        self.assertTrue(about, "README.md has no paragraph that mentions the mutation score")
        self.assertTrue(any("in its first run" in p for p in about),
                        f"README.md's mutation score paragraph does not say 'in its first run': {about}")


if __name__ == "__main__":
    unittest.main()
