import unittest


class CountSpacesAcceptance(unittest.TestCase):
    def test_count_spaces(self):
        from textkit.chars import count_spaces

        for text, expected in {
            # Text with no spaces counts 0, empty text included.
            "": 0, "abc": 0, "a-b_c.": 0,
            # Every space counts, repeats included, wherever it is.
            " ": 1, "   ": 3, "a b": 1, "a b c": 2, "a  b": 2, " a": 1, "a ": 1, "  a b  ": 5,
            # Other ASCII whitespace doesn't count.
            "\t": 0, "\n": 0, "\r\n": 0, "\v\f": 0, "a\tb\nc": 0, " \t \n ": 3,
            # Nor do other Unicode spaces: no-break, en, thin, zero-width, ideographic.
            " ": 0, " ": 0, " ": 0, "​": 0, "　": 0, "a  b　 c": 2,
            # Neither neighbour of U+0020 counts.
            "\x1f": 0, "!": 0, "\x1f !": 1,
        }.items():
            with self.subTest(text=text):
                self.assertEqual(count_spaces(text), expected)


if __name__ == "__main__":
    unittest.main()
