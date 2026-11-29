import unittest

import textkit


class LastWordAcceptance(unittest.TestCase):
    def test_last_word(self):
        self.assertEqual(textkit.last_word("a b c"), "c")
        self.assertEqual(textkit.last_word("  "), "")
