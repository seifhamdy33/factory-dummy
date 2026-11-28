"""Acceptance check for issue #29: textkit exports vowel_count."""
import unittest


class VowelCountAcceptance(unittest.TestCase):
    def test_done_when(self):
        from textkit import vowel_count

        self.assertEqual(vowel_count("Hello World"), 3)
        cases = {"": 0, "AEIOU": 5, "aeiou": 5, "rhythm": 0, "Python": 1}
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(vowel_count(text), expected)


if __name__ == "__main__":
    unittest.main()
