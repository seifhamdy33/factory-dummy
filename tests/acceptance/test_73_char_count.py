import unittest


class CharCountAcceptance(unittest.TestCase):
    def test_char_count(self):
        from textkit.stats import char_count

        self.assertEqual(char_count("ab c"), 4)
        self.assertEqual(char_count(""), 0)
        # Every character counts, whitespace included.
        for text, expected in {"   ": 3, " \t\n ": 4, "  a  b  ": 8}.items():
            with self.subTest(text=text):
                self.assertEqual(char_count(text), expected)


if __name__ == "__main__":
    unittest.main()
