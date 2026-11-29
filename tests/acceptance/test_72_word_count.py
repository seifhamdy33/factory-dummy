import unittest

import textkit


class WordCountAcceptance(unittest.TestCase):
    def test_word_count(self):
        from textkit.stats import word_count

        self.assertEqual(word_count("a b  c"), 3)
        self.assertEqual(word_count("   "), 0)
        for text in ("a b  c", "   ", "", " one\ttwo\nthree "):
            self.assertEqual(word_count(text), textkit.count_words(text))
