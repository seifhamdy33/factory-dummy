import unittest


class CountLongWordsAcceptance(unittest.TestCase):
    def test_count_long_words(self):
        from textkit.words import count_long_words

        for (text, n), expected in {
            # Blank text counts 0, whatever n is.
            ("", 0): 0, ("", 3): 0, ("", -1): 0, ("   ", 0): 0, ("   ", 2): 0, (" \t\n ", 0): 0, (" \t\n ", -1): 0,
            # Longer than n, so a word of exactly n characters doesn't count.
            ("hello", 4): 1, ("hello", 5): 0, ("hello", 6): 0, ("a bb ccc dddd", 2): 2, ("a bb ccc dddd", 3): 1,
            ("a bb ccc dddd", 4): 0,
            # n = 0 and negative n: every word is longer.
            ("a bb ccc", 0): 3, ("a bb ccc", -1): 3, ("a", 0): 1,
            # Long words count wherever they are, and each time they occur.
            ("long a b", 3): 1, ("a long b", 3): 1, ("a b long", 3): 1, ("long long Long", 3): 3,
            # Any run of whitespace separates words, as in textkit.count_words, and isn't part of a word's length.
            ("  one\ttwo\nthree  four ", 3): 2, ("a b c d e", 1): 0, ("   ab   ", 2): 0, ("abc\r\nde", 2): 1,
            ("abc def", 3): 0, ("abc defg", 3): 1,
            # Words are whitespace-separated only: punctuation and digits are characters of the word.
            ("end end.", 3): 1, ("well-known", 9): 1, ("well-known", 10): 0, ("12345 678", 3): 1,
            # Characters are those of len(): not UTF-8 bytes, UTF-16 units or combined glyphs.
            ("ééé", 3): 0, ("\U0001f600\U0001f600", 2): 0, ("é", 1): 1,
        }.items():
            with self.subTest(text=text, n=n):
                self.assertEqual(count_long_words(text, n), expected)


if __name__ == "__main__":
    unittest.main()
