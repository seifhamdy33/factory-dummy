"""Acceptance check for issue #32: textkit exports char_count."""
import unittest


class CharCountAcceptance(unittest.TestCase):
    def test_done_when(self):
        from textkit import char_count

        self.assertEqual(char_count(" a b "), 2)
        # Counts non-whitespace characters only.
        cases = {
            "": 0,
            " \t\n ": 0,
            "hello world": 10,
            "  a\tb\nc  ": 3,
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(char_count(text), expected)


if __name__ == "__main__":
    unittest.main()
