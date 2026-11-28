import unittest

from textkit import char_count, count_words, reverse_words, title_case


class Words(unittest.TestCase):
    def test_count_words(self):
        self.assertEqual(count_words("  two  words "), 2)
        self.assertEqual(count_words(""), 0)

    def test_title_case(self):
        self.assertEqual(title_case("hELLO wORLD"), "Hello World")

    def test_reverse_words(self):
        self.assertEqual(reverse_words("hello big world"), "world big hello")
        self.assertEqual(reverse_words("solo"), "solo")

    def test_reverse_words_empty(self):
        self.assertEqual(reverse_words(""), "")

    def test_reverse_words_whitespace_only(self):
        self.assertEqual(reverse_words("   "), "")
        self.assertEqual(reverse_words(" \t\n "), "")

    def test_reverse_words_extra_whitespace(self):
        self.assertEqual(reverse_words("  hello   big \t world \n"), "world big hello")

    def test_char_count(self):
        self.assertEqual(char_count("hello world"), 10)
        self.assertEqual(char_count("  hi,\n there! "), 9)

    def test_char_count_empty_and_whitespace_only(self):
        self.assertEqual(char_count(""), 0)
        self.assertEqual(char_count(" \t\n\r\f\v "), 0)

    def test_char_count_unicode_whitespace(self):
        # str.isspace() defines whitespace, so non-ASCII spaces such as U+00A0 and U+3000 are not counted.
        self.assertEqual(char_count("a\u00a0b\u3000c"), 3)
