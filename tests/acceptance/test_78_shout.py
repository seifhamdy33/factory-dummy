import unittest

import textkit
import textkit.words


class ShoutAcceptance(unittest.TestCase):
    def test_shout(self):
        self.assertEqual(textkit.words.shout("Hi there"), "HI THERE")
        self.assertEqual(textkit.words.shout(""), "")

    def test_shout_exported(self):
        self.assertIs(textkit.shout, textkit.words.shout)
        self.assertIn("shout", textkit.__all__)
