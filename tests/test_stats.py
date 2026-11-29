import unittest

from textkit.stats import char_count, longest_word, word_count


class Stats(unittest.TestCase):
    def test_word_count(self):
        self.assertEqual(word_count("hello big world"), 3)
        self.assertEqual(word_count("solo"), 1)

    def test_word_count_blank(self):
        self.assertEqual(word_count(""), 0)
        self.assertEqual(word_count(" \t\n "), 0)

    def test_word_count_mixed_whitespace(self):
        self.assertEqual(word_count("  one\ttwo\n\nthree  "), 3)

    def test_char_count(self):
        self.assertEqual(char_count("hello"), 5)
        self.assertEqual(char_count(""), 0)

    def test_char_count_whitespace(self):
        self.assertEqual(char_count(" \t\n "), 4)
        self.assertEqual(char_count("a\r\nb"), 4)

    def test_longest_word(self):
        self.assertEqual(longest_word("the quick brown fox"), "quick")
        self.assertEqual(longest_word("solo"), "solo")

    def test_longest_word_tie_first_wins(self):
        self.assertEqual(longest_word("ab cd ef"), "ab")
        self.assertEqual(longest_word("a bbb cc ddd"), "bbb")

    def test_longest_word_blank(self):
        self.assertEqual(longest_word(""), "")
        self.assertEqual(longest_word(" \t\n "), "")

    def test_longest_word_mixed_whitespace(self):
        self.assertEqual(longest_word("  ab\tcde\n\nfg  "), "cde")
