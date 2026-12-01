import unittest


class CountUpperAcceptance(unittest.TestCase):
    def test_count_upper(self):
        from textkit.chars import count_upper

        for text, expected in {
            # No upper-case letters counts 0, empty text included.
            "": 0, " \t\n ": 0, "abc": 0, "123": 0, "_-.,!?'": 0,
            # Every upper-case letter counts, repeats included, wherever it is.
            "A": 1, "Z": 1, "AAA": 3, "ABC": 3, "Abc": 1, "abC": 1, "aBc": 1, "aBcD": 2,
            # Only the upper-case letters of a mixed text count.
            "Hello, World!": 2, "A1 B2 c3": 2, "HTTP/2 ok": 4, "SNAKE_case": 5, " X ": 1,
            # The ASCII neighbours of A-Z and a-z don't count.
            "@[`{": 0,
            # Upper case is str.isupper: any script, not only ASCII.
            "É": 1, "é": 0, "Жж": 1, "Ωω": 1, "\U00010400\U00010428": 1,
            # str.isupper is also true of upper-case Roman numerals and circled capitals, which str.isalpha is not.
            "Ⅷⅷ": 1, "Ⓐⓐ": 1,
            # Title-case and uncased letters aren't upper case.
            "ǅ": 0, "中文": 0, "ª": 0, "ß": 0,
            # Characters, not graphemes: a combining accent adds nothing.
            "É": 1,
        }.items():
            with self.subTest(text=text):
                self.assertEqual(count_upper(text), expected)


if __name__ == "__main__":
    unittest.main()
