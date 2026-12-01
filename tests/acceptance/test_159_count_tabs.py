import unittest


class CountTabsAcceptance(unittest.TestCase):
    def test_count_tabs(self):
        from textkit.stats import count_tabs

        for text, expected in {
            # Text with no tabs counts 0, empty text included.
            "": 0, "abc": 0, "a-b_c.": 0,
            # Every tab counts, repeats included, wherever it is.
            "\t": 1, "\t\t\t": 3, "a\tb": 1, "a\tb\tc": 2, "a\t\tb": 2, "\ta": 1, "a\t": 1, "\t\ta\t\tb\t": 5,
            "a\tb\nc\td": 2,
            # Other ASCII whitespace doesn't count.
            " ": 0, "        ": 0, "\n": 0, "\r\n": 0, "\v\f": 0, "a b\nc": 0, "\t \t\n\t": 3,
            # Nor do other Unicode tabs and spaces: vertical-tab symbol, tab symbol, no-break, ideographic, next line.
            "\u240b": 0, "\u2409": 0, "\u00a0": 0, "\u3000": 0, "\x85": 0, "a\tb\u2409c": 1,
            # Neither neighbour of U+0009 counts, nor does a tab written as an escape sequence.
            "\x08": 0, "\x08\t\n": 1, r"\t": 0,
        }.items():
            with self.subTest(text=text):
                self.assertEqual(count_tabs(text), expected)


if __name__ == "__main__":
    unittest.main()
