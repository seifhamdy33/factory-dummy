import unittest


class LongestWordAcceptance(unittest.TestCase):
    def test_longest_word(self):
        from textkit.stats import longest_word

        # The first of the longest words wins a tie ("bbb" before "ddd").
        self.assertEqual(longest_word("a bbb cc ddd"), "bbb")
        self.assertEqual(longest_word("  "), "")
        # Whitespace-separated words, as in textkit.count_words; blank text gives "".
        for text, expected in {"": "", " \t\n ": "", "hello": "hello", "  ab\tcde\nfg  ": "cde",
                               "xx yy zz": "xx"}.items():
            with self.subTest(text=text):
                self.assertEqual(longest_word(text), expected)


if __name__ == "__main__":
    unittest.main()
