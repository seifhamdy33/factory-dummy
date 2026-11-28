import unittest

from textkit import count_words, reverse_words, title_case


class Words(unittest.TestCase):
    def test_count_words(self):
        self.assertEqual(count_words("  two  words "), 2)
        self.assertEqual(count_words(""), 0)

    def test_title_case(self):
        self.assertEqual(title_case("hELLO wORLD"), "Hello World")

    def test_truncate_words(self):
        from textkit import truncate_words
        self.assertEqual(truncate_words("a b c", 2), "a b")
        self.assertEqual(truncate_words("a b c", 0), "")
        self.assertEqual(truncate_words("a  b", 5), "a b")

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

    def test_first_word(self):
        from textkit import first_word
        self.assertEqual(first_word("  hello big world"), "hello")
        self.assertEqual(first_word("   "), "")

    def test_truncate_words_negative(self):  # a surviving mutant from the onboarding sample (n <= 0 -> n == 0)
        from textkit import truncate_words
        self.assertEqual(truncate_words("a b c", -1), "")
