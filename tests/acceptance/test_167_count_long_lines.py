import unittest


class CountLongLinesAcceptance(unittest.TestCase):
    def test_count_long_lines(self):
        from textkit.lines import count_long_lines

        for (text, n), expected in {
            # Empty text has no lines, so it counts 0 whatever n is.
            ("", 0): 0, ("", 3): 0, ("", -1): 0,
            # Longer than n, so a line of exactly n characters doesn't count.
            ("hello", 4): 1, ("hello", 5): 0, ("hello", 6): 0, ("a\nbb\nccc\ndddd", 2): 2, ("a\nbb\nccc\ndddd", 3): 1,
            ("a\nbb\nccc\ndddd", 4): 0,
            # Long lines count wherever they are, and each time they occur.
            ("long\na\nb", 3): 1, ("a\nlong\nb", 3): 1, ("a\nb\nlong", 3): 1, ("long\nlong\nLong", 3): 3,
            # Lines are counted, not words or characters.
            ("one two three", 3): 1, ("one two\nthree", 5): 1, ("a b c", 4): 1, ("a b c", 5): 0,
            # An empty line has 0 characters: longer than a negative n only.
            ("\n", 0): 0, ("\n", -1): 1, ("\n\n", -1): 2, ("a\n\nbb", 0): 2, ("a\n\nbb", -1): 3, ("\r\n\r\n", 0): 0,
            # A final line break adds no line, and line breaks aren't part of a line's length.
            ("abc\n", 2): 1, ("abc\n", 3): 0, ("abc\r\n", 3): 0, ("abc\n", -1): 1, ("abc\ndef\n", 3): 0,
            ("abc\r\ndefg", 3): 1,
            # "\r\n" is one line break, a lone "\r" is one, "\n\r" is two.
            ("abc\r\ndef", -1): 2, ("abc\rdef", 2): 2, ("abc\rdef", 3): 0, ("abc\n\rdef", -1): 3,
            # Every other line break of str.splitlines ends a line.
            ("abc\vdef", 2): 2, ("abc\fdef", 2): 2, ("abc\x1cdef", 2): 2, ("abc\x1ddef", 2): 2, ("abc\x1edef", 2): 2,
            ("abc\x85def", 2): 2, ("abc def", 2): 2, ("abc def", 2): 2,
            # Other controls and an escaped "\n" are part of the line.
            ("a\x08b", 2): 1, ("a\x1fb", 2): 1, (r"a\nb", 3): 1,
            # Spaces and tabs count, at either end and in lines of nothing else.
            ("  a", 2): 1, ("a  ", 2): 1, ("a\t\t", 2): 1, ("   ", 2): 1, ("   ", 3): 0, ("a\n   \nb", 2): 1,
            ("a b", 2): 1,
            # Characters are those of len(): not UTF-8 bytes, UTF-16 units or combined glyphs.
            ("ééé", 3): 0, ("\U0001f600\U0001f600", 2): 0, ("é", 1): 1,
        }.items():
            with self.subTest(text=text, n=n):
                self.assertEqual(count_long_lines(text, n), expected)


if __name__ == "__main__":
    unittest.main()
