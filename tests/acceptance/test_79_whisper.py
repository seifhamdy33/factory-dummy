import unittest

import textkit
import textkit.words


class WhisperAcceptance(unittest.TestCase):
    def test_whisper(self):
        self.assertEqual(textkit.words.whisper("Hi THERE"), "hi there")
        self.assertEqual(textkit.words.whisper(""), "")

    def test_whisper_exported(self):
        self.assertIs(textkit.whisper, textkit.words.whisper)
        self.assertIn("whisper", textkit.__all__)
