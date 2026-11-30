import unittest


class CountDigitsAsciiAcceptance(unittest.TestCase):
    def test_count_digits_ascii(self):
        from textkit.chars import count_digits_ascii

        for text, expected in {
            # No digits counts 0.
            "": 0, " \t\n ": 0, "abc": 0, "_-.,!?'": 0,
            # Each of 0-9 counts, and repeats count every time.
            **{d: 1 for d in "0123456789"}, "0123456789": 10, "000": 3,
            # Only the digits of a mixed text count, wherever they are.
            "a1b22": 3, "-1.5e3": 3, " 4 2 ": 2, "1\n2\n": 2, "x9": 1, "9x": 1,
            # The ASCII neighbours of 0 and 9 are not digits.
            "/": 0, ":": 0, "/0:9": 2,
            # Decimal digits of other scripts don't count: Arabic-Indic, Devanagari, fullwidth.
            "٣": 0, "३": 0, "３": 0,
            # Nor do superscripts, circled digits, fractions or Roman numerals.
            "²": 0, "①": 0, "½": 0, "Ⅷ": 0,
            # Only the ASCII digits of a text that mixes scripts count.
            "1٣2３²": 2,
        }.items():
            with self.subTest(text=text):
                self.assertEqual(count_digits_ascii(text), expected)


if __name__ == "__main__":
    unittest.main()
