import unittest


class AverageWordLengthAcceptance(unittest.TestCase):
    def test_average_word_length(self):
        from textkit.stats import average_word_length

        # The Done-when line: "ab" (2) and "abcd" (4) average to 3.0; blank text gives 0.0.
        self.assertEqual(average_word_length("ab abcd"), 3.0)
        self.assertEqual(average_word_length("  "), 0.0)
        # Whitespace-separated words, as in textkit.count_words; the result is always a float.
        for text, expected in {"": 0.0, " \t\n ": 0.0, "hello": 5.0, "  ab\tcde\nf  ": 2.0,
                               "a bb": 1.5}.items():
            with self.subTest(text=text):
                result = average_word_length(text)
                self.assertIsInstance(result, float)
                self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()
