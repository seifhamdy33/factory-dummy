import unittest

from textkit import count_words, title_case


class Words(unittest.TestCase):
    def test_count_words(self):
        self.assertEqual(count_words("  two  words "), 2)
        self.assertEqual(count_words(""), 0)

    def test_title_case(self):
        self.assertEqual(title_case("hELLO wORLD"), "Hello World")
