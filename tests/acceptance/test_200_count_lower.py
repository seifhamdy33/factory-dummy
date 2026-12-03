import unittest
from pathlib import Path

PIN = Path(__file__).resolve().parents[1] / "test_chars_api.py"


class CountLowerAcceptance(unittest.TestCase):
    def test_count_lower(self):
        from textkit.chars import count_lower

        for text, expected in {
            "": 0, "aBc d1": 3, "abc": 3, "ABC": 0, "123 !?": 0, "   ": 0, "Hello, World": 8,
            "éÉ": 1, "straße": 6,
        }.items():
            with self.subTest(text=text):
                self.assertEqual(count_lower(text), expected)

    def test_public_api_pin_lists_it(self):
        self.assertRegex(PIN.read_text(encoding="utf-8"), r"""["']count_lower["']""")


if __name__ == "__main__":
    unittest.main()
