import unittest


class ShortestLineAcceptance(unittest.TestCase):
    def test_shortest_line(self):
        from textkit.lines import shortest_line

        for text, expected in {
            # Empty text has no lines.
            "": 0,
            # The length of the shortest line, wherever it is: only, first, in the middle or last; ties change nothing.
            "a": 1, "abc": 3, "a\nbb\nccc": 1, "bb\na\nccc": 1, "ccc\nbb\na": 1, "bbb\ncc\ndd": 2, "aa\nbb": 2,
            # Length is not alphabetical order or word count.
            "z\naa": 1, "aaa\nzz": 2, "a b c\nlong": 4, "10\n9": 1,
            # An empty line is a line, so it makes the result 0.
            "\n": 0, "\n\n": 0, "\r\n\r\n": 0, "\n\na": 0, "a\n\nbb": 0, "a\n\n": 0, "\r\nab": 0,
            # A final line break adds no line, and line breaks aren't counted.
            "ab\n": 2, "ab\r\n": 2, "ab\ncd\n": 2, "a\r\nbbb": 1, "abc\r\nab\r\n": 2,
            # "\r\n" is one line break, a lone "\r" is one, "\n\r" is two.
            "abc\rab": 2, "abc\n\rab": 0,
            # Every other line break of str.splitlines ends a line.
            "abc\vab": 2, "abc\fab": 2, "abc\x1cab": 2, "abc\x1dab": 2, "abc\x1eab": 2, "abc\x85ab": 2,
            "abc ab": 2, "abc ab": 2,
            # Other controls and an escaped "\n" are part of the line.
            "a\x08b": 3, "a\x1fb": 3, r"a\nb": 4,
            # Spaces and tabs count, at either end and in lines of nothing else.
            "  a\nbbbb": 3, "a  \nbbbb": 3, " ": 1, "a b\n\t\t": 2, "   \naaaa": 3, "a b": 3,
            # Length is in characters, as in len: not UTF-8 bytes, UTF-16 units or combined glyphs.
            "éé\nabc": 2, "\U0001f600\nab": 1, "é\nabc": 2,
        }.items():
            with self.subTest(text=text):
                self.assertEqual(shortest_line(text), expected)


if __name__ == "__main__":
    unittest.main()
