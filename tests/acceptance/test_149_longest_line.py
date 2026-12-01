import unittest


class LongestLineAcceptance(unittest.TestCase):
    def test_longest_line(self):
        from textkit.lines import longest_line

        for text, expected in {
            # The examples of the issue.
            "a\nbb c\r\nddd e\nf": "ddd e", "aa\nbb": "aa", "": "",
            # The longest line wins wherever it is: only, first, in the middle or last.
            "a": "a", "bbb\na\ncc": "bbb", "a\nbbb\ncc": "bbb", "a\ncc\nbbb": "bbb",
            # The first of the longest lines wins a tie, whatever their order in the alphabet or their case.
            "bb\naa": "bb", "a\nzz\nbb\nc\nyy": "zz", "b\na\nB": "b", "aa\nb\ncc": "aa",
            # Length is not alphabetical order or word count, and digits are ordinary text.
            "z\naa": "aa", "a b c\nlonger": "longer", "9\n10": "10",
            # Spaces and tabs count and are kept, inside a line and at either end.
            "a b\ncc": "a b", "  a\nbb": "  a", "a  \nbb": "a  ", "\ta\t\nbb": "\ta\t", "abc\n a  ": " a  ",
            "a   b\ncccc": "a   b", " ": " ", "a\n  \nb": "  ", "   \na": "   ", "a\n \nb": "a",
            # Only empty lines: the longest is "".
            "\n": "", "\n\n": "", "\r\n\r\n": "", "\n\na": "a", "a\n\n": "a",
            # The line break is neither returned nor counted: one that ends a line breaks no tie and adds no length.
            "a\n": "a", "a\r\n": "a", "aa\nbb\n": "aa", "aa\nbb\r\ncc": "aa", "a\r\nbb": "bb", "a\r\nb": "a",
            "\r\na": "a",
            # "\r\n" is one line break, and a lone "\r" is one; "\n\r" is two.
            "a\r\nbbb\r\ncc\r\n": "bbb", "a\rbb": "bb", "aa\rb": "aa", "aa\n\rb": "aa", "a\n\rbb": "bb",
            # Every other line break of str.splitlines() ends a line, in any mix.
            "aa\vbb": "aa", "aa\fbb": "aa", "aa\x1cbb": "aa", "aa\x1dbb": "aa", "aa\x1ebb": "aa", "aa\x85bb": "aa",
            "aa\u2028bb": "aa", "aa\u2029bb": "aa", "a\nbb\r\nccc\vdd\u2029e": "ccc",
            # Their neighbours, other controls and Unicode spaces are part of the line, as is an escaped "\n".
            "a\x08b\ncc": "a\x08b", "a\x1bb\ncc": "a\x1bb", "a\x1fb\ncc": "a\x1fb", "a\x84b\ncc": "a\x84b",
            "a\x86b\ncc": "a\x86b", "a\u2027b\ncc": "a\u2027b", "a\u202ab\ncc": "a\u202ab",
            "a\u00a0b\ncc": "a\u00a0b", "a\u200bb\ncc": "a\u200bb", "a\u3000b\ncc": "a\u3000b", r"a\nb": r"a\nb",
            # Length is in characters, as in len(): not UTF-8 bytes, UTF-16 units or combined glyphs.
            "\u00e9\u00e9\nabc": "abc", "\U0001f600\nab": "ab", "ab\ne\u0301\u0301": "e\u0301\u0301",
        }.items():
            with self.subTest(text=text):
                self.assertEqual(longest_line(text), expected)


if __name__ == "__main__":
    unittest.main()
