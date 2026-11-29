import unittest

from textkit.stats import char_count, word_count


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
