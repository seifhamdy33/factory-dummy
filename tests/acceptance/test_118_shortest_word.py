import unittest


class ShortestWordAcceptance(unittest.TestCase):
    def test_shortest_word(self):
        from textkit.stats import shortest_word

        for text, expected in {
            # Blank text gives "".
            "": "", "  ": "", " \t\n ": "",
            # The shortest word, wherever it is.
            "hello": "hello", "a bbb cc": "a", "bbb a cc": "a", "ccc bb a": "a",
            # The first of the shortest words wins a tie, even when a later one sorts first.
            "ccc bb dddd aa": "bb", "yy xx zz": "yy", "B a": "B",
            # Words are separated by any whitespace, and punctuation is part of a word.
            "  abc\tde\nfghi  ": "de", "a, bc": "a,", "don't it's": "it's",
            # Length is in characters, not bytes: "éé" is shorter than "abc".
            "abc éé": "éé",
        }.items():
            with self.subTest(text=text):
                self.assertEqual(shortest_word(text), expected)


if __name__ == "__main__":
    unittest.main()
