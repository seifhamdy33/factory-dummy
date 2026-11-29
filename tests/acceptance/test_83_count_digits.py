import unittest


class CountDigitsAcceptance(unittest.TestCase):
    def test_count_digits(self):
        from textkit.chars import count_digits

        self.assertEqual(count_digits("a1b22"), 3)
        self.assertEqual(count_digits(""), 0)


if __name__ == "__main__":
    unittest.main()
