import unittest


class LineCountAcceptance(unittest.TestCase):
    def test_line_count(self):
        from textkit.lines import line_count

        for text, expected in {
            # Empty text has no lines; any other text without a line break is one, blank or not.
            "": 0, "a": 1, " ": 1, "\t": 1, "a b": 1,
            # Blank lines count, whether they are empty or only whitespace.
            "a\n\nb": 3, "\n\na": 3, "a\n \t\nb": 3,
            # A final line break adds no line, but a break before it does.
            "\n": 1, "a\n": 1, "a\nb": 2, "a\nb\n": 2, "a\n\n": 2, "\n\n": 2, "a\n ": 2,
            # "\r\n" is one line break, and a lone "\r" is one; "\n\r" is two.
            "a\r\nb\n": 2, "a\r\nb": 2, "\r\n": 1, "a\r\n\r\nb": 3, "a\rb": 2, "a\r": 1, "a\r\rb": 3, "a\n\rb": 3,
            # Every other line break of str.splitlines() counts, in any mix.
            "a\vb": 2, "a\fb": 2, "a\x1cb": 2, "a\x1db": 2, "a\x1eb": 2, "a\x85b": 2, "a\u2028b": 2, "a\u2029b": 2,
            "a\u2028": 1, "a\nb\r\nc\vd\u2029e": 5,
            # Their neighbours, other controls and Unicode spaces are not line breaks, nor is an escaped "\n".
            "a\x08b": 1, "a\x1bb": 1, "a\x1fb": 1, "a\x84b": 1, "a\x86b": 1, "a\u2027b": 1, "a\u202ab": 1,
            "a\u00a0b": 1, "a\u200bb": 1, "a\u3000b": 1, r"a\nb": 1,
        }.items():
            with self.subTest(text=text):
                self.assertEqual(line_count(text), expected)


if __name__ == "__main__":
    unittest.main()
