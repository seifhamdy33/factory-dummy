"""Acceptance check for issue #139: README.md's paragraph on the mutation score says what the score covers.

The paragraph is found by the words `mutation score` and read as rendered Markdown, across soft line breaks. Only the
words `for the whole package` in it are checked (in any case), so the rest of its wording and of README.md are free to
change.
"""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class ReadmeMutationScoreScopeAcceptance(unittest.TestCase):
    def test_done_when(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        paragraphs = (" ".join(p.split()) for p in text.split("\n\n"))
        found = [p.lower() for p in paragraphs if "mutation score" in p.lower()]
        self.assertTrue(found, "README.md has no paragraph that mentions the mutation score")
        self.assertTrue(
            any("for the whole package" in p for p in found),
            "README.md's mutation score paragraph does not say `for the whole package`",
        )


if __name__ == "__main__":
    unittest.main()
