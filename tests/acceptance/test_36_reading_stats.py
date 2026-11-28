import dataclasses
import unittest


class ReadingStatsAcceptance(unittest.TestCase):
    def stats(self, text):
        from textkit.stats import reading_stats
        return reading_stats(text)

    def test_basic(self):
        from textkit.stats import ReadingStats
        self.assertEqual(self.stats("Hi there. How are you?"), ReadingStats(2, 5, 2.5))

    def test_empty(self):
        from textkit.stats import ReadingStats
        self.assertEqual(self.stats(""), ReadingStats(0, 0, 0.0))
        self.assertEqual(self.stats("   \n\t "), ReadingStats(0, 0, 0.0))

    def test_punctuation(self):
        r = self.stats("Wait... what?! Yes.")
        self.assertEqual(r.sentences, 3)
        self.assertEqual(self.stats("-- Hi.").words, 1)

    def test_rounding(self):
        r = self.stats("a b c d. e f g h. i j.")
        self.assertEqual((r.sentences, r.words), (3, 10))
        self.assertEqual(r.avg_words_per_sentence, 3.33)

    def test_export(self):
        from textkit import ReadingStats, reading_stats
        r = reading_stats("One.")
        self.assertIsInstance(r, ReadingStats)
        with self.assertRaises(dataclasses.FrozenInstanceError):
            r.words = 5


if __name__ == "__main__":
    unittest.main()
