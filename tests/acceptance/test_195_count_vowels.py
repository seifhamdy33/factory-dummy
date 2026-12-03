import re
import unittest
from pathlib import Path

PIN = Path(__file__).resolve().parents[1] / "test_chars_api.py"


class CountVowelsAcceptance(unittest.TestCase):
    def test_count_vowels(self):
        from textkit.chars import count_vowels

        for text, expected in {
            "": 0, "aeiouAEIOU": 10, "rhythm": 0, "y": 0, "Y": 0, "éü": 0, "Hello, World": 3,
            "aaa": 3, "xyz123 !": 0, "AEIOU": 5, "aeiou": 5, "ÀÉ": 0,
        }.items():
            with self.subTest(text=text):
                self.assertEqual(count_vowels(text), expected)

    def test_public_api_pin_lists_it(self):
        self.assertRegex(PIN.read_text(encoding="utf-8"), r"""["']count_vowels["']""")


if __name__ == "__main__":
    unittest.main()
