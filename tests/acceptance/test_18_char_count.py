"""Acceptance check for issue #18: textkit exports char_count."""
import unittest


class CharCountAcceptance(unittest.TestCase):
    def test_done_when(self):
        from textkit import char_count

        self.assertEqual(char_count(" a b\tc "), 3)
        self.assertEqual(char_count(""), 0)
        # Counts every non-whitespace character, so whitespace-only input is 0 and words count letter by letter.
        cases = {
            " \t\n ": 0,
            "hello world": 10,
            "  hi,\n there! ": 9,
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(char_count(text), expected)


if __name__ == "__main__":
    unittest.main()
