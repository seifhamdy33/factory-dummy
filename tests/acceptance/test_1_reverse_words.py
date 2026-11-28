"""Acceptance check for issue #1: textkit exports reverse_words."""
import unittest


class ReverseWordsAcceptance(unittest.TestCase):
    def test_done_when(self):
        from textkit import reverse_words

        self.assertEqual(reverse_words("hello big world"), "world big hello")
        # Splits on whitespace and joins with single spaces, like count_words and title_case.
        cases = {
            "": "",
            "   ": "",
            " \t\n ": "",
            "  hello   big \t world \n": "world big hello",
            "solo": "solo",
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(reverse_words(text), expected)


if __name__ == "__main__":
    unittest.main()
