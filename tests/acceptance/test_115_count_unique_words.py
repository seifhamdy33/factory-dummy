import unittest


class CountUniqueWordsAcceptance(unittest.TestCase):
    def test_count_unique_words(self):
        from textkit.words import count_unique_words

        for text, expected in {
            # Blank text counts 0.
            "": 0, "   ": 0, " \t\n ": 0,
            # A repeated word counts once, wherever it repeats.
            "hello": 1, "a a": 1, "a b a": 2, "a b a b c": 3, "a b c": 3,
            # Any run of whitespace separates words, as in textkit.count_words.
            "  one\ttwo\nthree  two ": 3,
            # Case-sensitive.
            "A a": 2, "The the THE the": 3,
            # Words are whitespace-separated only: punctuation is part of the word.
            "end end. end,": 3,
        }.items():
            with self.subTest(text=text):
                self.assertEqual(count_unique_words(text), expected)


if __name__ == "__main__":
    unittest.main()
