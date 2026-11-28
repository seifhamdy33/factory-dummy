import unittest

import textkit
from textkit import ReadingStats, reading_stats


class Stats(unittest.TestCase):
    def test_no_terminal_punctuation_is_one_sentence(self):
        self.assertEqual(reading_stats("just some words"), ReadingStats(1, 3, 3.0))

    def test_punctuation_inside_a_token_is_not_a_boundary(self):
        # The dot in "3.5" has no whitespace after it, so it doesn't end a sentence.
        self.assertEqual(reading_stats("It costs 3.5 today.").sentences, 1)

    def test_abbreviation_counts_as_a_boundary(self):
        self.assertEqual(reading_stats("Dr. Smith is here.").sentences, 2)

    def test_ellipsis_is_a_boundary(self):
        # No ellipsis handling (non-goal): a "..." run followed by whitespace or the end ends a sentence.
        self.assertEqual(reading_stats("a ... b").sentences, 2)
        self.assertEqual(reading_stats("Wait..."), ReadingStats(1, 1, 1.0))

    def test_newline_ends_a_sentence(self):
        self.assertEqual(reading_stats("One.\nTwo!\n").sentences, 2)

    def test_only_sentence_punctuation_gives_zero(self):
        for text in ("...", "?! .", " ! "):
            with self.subTest(text=text):
                self.assertEqual(reading_stats(text), ReadingStats(0, 0, 0.0))

    def test_segment_without_words_still_counts_as_a_sentence(self):
        # The spec counts non-empty segments; "--" is a non-empty segment with no word in it.
        self.assertEqual(reading_stats("-- ."), ReadingStats(1, 0, 0.0))

    def test_digits_and_unicode_letters_are_words(self):
        self.assertEqual(reading_stats("42 café — ok.").words, 3)

    def test_rounds_to_two_decimals(self):
        self.assertEqual(reading_stats("a b. c.").avg_words_per_sentence, 1.5)
        self.assertEqual(reading_stats("a b. c. d.").avg_words_per_sentence, 1.33)
        self.assertEqual(reading_stats("a b. c d. e.").avg_words_per_sentence, 1.67)

    def test_in_all(self):
        self.assertIn("reading_stats", textkit.__all__)
        self.assertIn("ReadingStats", textkit.__all__)


if __name__ == "__main__":
    unittest.main()
