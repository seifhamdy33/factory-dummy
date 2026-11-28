"""Acceptance checks for issue #36: textkit.reading_stats."""
import dataclasses
import unittest


class ReadingStatsAcceptance(unittest.TestCase):
    def test_basic(self):
        from textkit import ReadingStats, reading_stats

        self.assertEqual(reading_stats("Hi there. How are you?"), ReadingStats(2, 5, 2.5))

    def test_empty(self):
        from textkit import ReadingStats, reading_stats

        for text in ("", "   ", " \t\n "):
            with self.subTest(text=text):
                self.assertEqual(reading_stats(text), ReadingStats(0, 0, 0.0))

    def test_punctuation(self):
        from textkit import reading_stats

        # Runs of . ! ? are one boundary.
        self.assertEqual(reading_stats("Wait... what?! Yes.").sentences, 3)
        # A token with no letter or digit is not a word.
        self.assertEqual(reading_stats("Stop -- now.").words, 2)

    def test_rounding(self):
        from textkit import ReadingStats, reading_stats

        stats = reading_stats("One two three. Four five six. Seven eight nine ten.")
        self.assertEqual(stats, ReadingStats(3, 10, 3.33))

    def test_export(self):
        from textkit import ReadingStats, reading_stats

        stats = reading_stats("Hi there.")
        self.assertIsInstance(stats, ReadingStats)
        with self.assertRaises(dataclasses.FrozenInstanceError):
            stats.words = 99


if __name__ == "__main__":
    unittest.main()
