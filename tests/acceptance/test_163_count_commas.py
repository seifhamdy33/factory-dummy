import unittest


class CountCommasAcceptance(unittest.TestCase):
    def test_count_commas(self):
        from textkit.stats import count_commas

        for text, expected in {
            # Text with no commas counts 0, empty text included.
            "": 0, "abc": 0, "a-b_c.": 0, " \t\n": 0,
            # Every comma counts, repeats included, wherever it is.
            ",": 1, ",,,": 3, "a,b": 1, "a,b,c": 2, "a,,b": 2, ",a": 1, "a,": 1, ",,a,,b,": 5,
            "a, b\nc, d": 2, "1,000,000": 2,
            # Other ASCII punctuation doesn't count, nor do the neighbours of U+002C ("+" and "-").
            ".": 0, ";": 0, ":": 0, "'": 0, "`": 0, "+": 0, "-": 0, "+,-": 1, "a;b,c.d": 1,
            # Nor do other Unicode commas: fullwidth, ideographic, small, Arabic, low quote, combining comma above.
            "，": 0, "、": 0, "﹐": 0, "،": 0, "‚": 0, "a̓": 0, "a,b，c": 1,
        }.items():
            with self.subTest(text=text):
                self.assertEqual(count_commas(text), expected)


if __name__ == "__main__":
    unittest.main()
