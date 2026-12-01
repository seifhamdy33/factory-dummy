import unittest


class BlankLineCountAcceptance(unittest.TestCase):
    def test_blank_line_count(self):
        from textkit.lines import blank_line_count

        for text, expected in {
            # The examples of the issue.
            "a\n\n \t\nb\n": 2, "a\nb": 0, "": 0,
            # A line is blank if it is empty or only whitespace, not if it merely starts or ends with whitespace.
            " ": 1, "\t": 1, " \t ": 1, "a": 0, " a": 0, "a ": 0, "\ta\t\n b \n": 0, "0": 0, "a b": 0,
            # Blank lines count wherever they are: first, last, in a row or apart.
            "\na": 1, "\n\na": 2, "a\n\nb": 1, "a\n\n\nb": 2, "a\n\nb\n \nc": 2, " \na\n\t": 2, "a\n ": 1,
            # A final line break adds no line, but a break before it does.
            "a\n": 0, "a\nb\n": 0, "\n": 1, " \n": 1, "a\n\n": 1, "\n\n": 2, "a\n \n": 1,
            # "\r\n" is one line break, and a lone "\r" is one; "\n\r" is two.
            "a\r\nb\r\n": 0, "\r\n": 1, "a\r\n\r\nb": 1, "a\r\n \r\nb": 1, "\r\n\r\n": 2, "a\rb": 0, "a\r\rb": 1,
            "a\n\rb": 1,
            # Every other line break of str.splitlines() ends a line, in any mix.
            "a\v\vb": 1, "a\f\fb": 1, "a\x1c\x1cb": 1, "a\x1d\x1db": 1, "a\x1e\x1eb": 1, "a\x85\x85b": 1,
            "a  b": 1, "a  b": 1, "a\vb": 0, "a b": 0, "\x1c": 1, "a\n\v  \r\nb": 3,
            # Whitespace is that of str.isspace(), Unicode included, and no other invisible character.
            "\x1f": 1, " ": 1, " ": 1, "　": 1, "a\n  \t\nb": 1, "​": 0, "﻿": 0,
            "\x00": 0, "\x08": 0,
            # An escaped line break or tab is ordinary text.
            r"\n": 0, r"\t": 0,
        }.items():
            with self.subTest(text=text):
                self.assertEqual(blank_line_count(text), expected)


if __name__ == "__main__":
    unittest.main()
