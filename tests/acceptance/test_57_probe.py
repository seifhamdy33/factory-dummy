import unittest
from textkit.words import first_word

class Probe(unittest.TestCase):
    def test_first(self):
        self.assertEqual(first_word("a  b"), "a")
