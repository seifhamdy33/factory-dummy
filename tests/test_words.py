import unittest

from textkit import count_words, reverse_words, title_case, vowel_count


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


class VowelCount(unittest.TestCase):
    def test_mixed_case(self):
        self.assertEqual(vowel_count("Hello World"), 3)
        self.assertEqual(vowel_count("AEIOU aeiou"), 10)

    def test_empty_and_no_vowels(self):
        self.assertEqual(vowel_count(""), 0)
        self.assertEqual(vowel_count("rhythm xyz"), 0)
