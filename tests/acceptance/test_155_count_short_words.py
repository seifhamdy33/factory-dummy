import unittest


class CountShortWordsAcceptance(unittest.TestCase):
    def test_count_short_words(self):
        from textkit.words import count_short_words

        for (text, n), expected in {
            # Blank text counts 0, whatever n is.
            ("", 0): 0, ("", 3): 0, ("", -1): 0, ("   ", 1): 0, ("   ", 5): 0, (" \t\n ", 1): 0, (" \t\n ", 9): 0,
            # Shorter than n, so a word of exactly n characters doesn't count.
            ("hello", 4): 0, ("hello", 5): 0, ("hello", 6): 1, ("a bb ccc dddd", 2): 1, ("a bb ccc dddd", 3): 2,
            ("a bb ccc dddd", 4): 3, ("a bb ccc dddd", 5): 4,
            # n = 0, n = 1 and negative n: no word is shorter.
            ("a bb ccc", 0): 0, ("a bb ccc", -1): 0, ("a bb ccc", -5): 0, ("a b c", 1): 0,
            # Short words count wherever they are, and each time they occur.
            ("a long word", 3): 1, ("long a word", 3): 1, ("long word a", 3): 1, ("a a A", 2): 3,
            # Any run of whitespace separates words, as in textkit.count_words, and isn't part of a word's length.
            ("  one\ttwo\nthree  four ", 4): 2, ("a b c d e", 2): 5, ("   ab   ", 3): 1, ("abc\r\nde", 3): 1,
            ("abc def", 4): 2, ("abc de", 3): 1, ("a bb", 3): 2,
            # Words are whitespace-separated only: punctuation and digits are characters of the word.
            ("end end.", 4): 1, ("well-known", 10): 0, ("well-known", 11): 1, ("12345 678", 4): 1,
            # Characters are those of len(): not UTF-8 bytes, UTF-16 units or combined glyphs.
            ("ééé", 4): 1, ("\U0001f600\U0001f600", 3): 1, ("é", 2): 0, ("é", 3): 1,
        }.items():
            with self.subTest(text=text, n=n):
                self.assertEqual(count_short_words(text, n), expected)


if __name__ == "__main__":
    unittest.main()
