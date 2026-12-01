import unittest


class CountDigitCharsAcceptance(unittest.TestCase):
    def test_count_digit_chars(self):
        import textkit
        from textkit.marks import count_digit_chars

        for text, expected in {
            # The issue's own examples.
            "a1b22": 3, "abc": 0, "": 0, "²٣": 2, "½Ⅷ": 0,
            # Text with no digits counts 0, including the ASCII neighbours of "0" and "9" and other number signs.
            " \t\n": 0, "/": 0, ":": 0, "+-.,": 0, "/0:": 1, "/9:": 1,
            # Every digit counts, repeats included, wherever it is: digit characters, not numbers or runs of digits.
            "0": 1, "0123456789": 10, "777": 3, "1a": 1, "a1": 1, "3.14": 3, "-12": 2, "1e5": 2, "1\n2\t3": 3,
            # Decimals of other scripts count: Devanagari, Thai, fullwidth, mathematical bold (above U+FFFF).
            "१": 1, "๓": 1, "５": 1, "\U0001d7ce": 1,
            # So do digits that are not decimals: superscript and subscript two, circled one, digit one full stop.
            "¹": 1, "₂": 1, "①": 1, "⒈": 1,
            # Other numerics don't: one quarter, Roman one, CJK one, circled ten.
            "¼": 0, "Ⅰ": 0, "一": 0, "⑩": 0,
            "a1²٣½Ⅷ": 3,
        }.items():
            with self.subTest(text=text):
                self.assertEqual(count_digit_chars(text), expected)

        with self.subTest("every code point, alone"):
            wrong = [f"U+{cp:04X}" for cp in range(0x110000) if count_digit_chars(chr(cp)) != chr(cp).isdigit()]
            self.assertEqual(wrong, [])
        with self.subTest("every code point once, together"):
            every = "".join(map(chr, range(0x110000)))
            self.assertEqual(count_digit_chars(every), sum(map(str.isdigit, every)))
        with self.subTest("not re-exported from textkit"):
            self.assertFalse(hasattr(textkit, "count_digit_chars"))


if __name__ == "__main__":
    unittest.main()
