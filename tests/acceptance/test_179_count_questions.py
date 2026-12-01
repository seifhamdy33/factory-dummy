import unittest


class CountQuestionsAcceptance(unittest.TestCase):
    def test_count_questions(self):
        import textkit
        from textkit.marks import count_questions

        for text, expected in {
            # The issue's own examples.
            "a?b??": 3, "a!b.": 0, "\uff1f\u00bf\u203d": 0, "": 0,
            # Text with no question marks counts 0.
            "abc": 0, " \t\n": 0,
            # Every question mark counts, repeats included, wherever it is.
            "?": 1, "???": 3, "a?b": 1, "?a": 1, "a?": 1, "??a??b?": 5, "who?\nwhat? why?": 3, "?!?": 2,
            # Other ASCII punctuation doesn't count, nor do the neighbours of U+003F (">" and "@").
            "!": 0, ".": 0, ";": 0, ",": 0, ">": 0, "@": 0, ">?@": 1,
            # Nor do other Unicode question marks: small, Greek, Arabic, Armenian, doubled, with an exclamation mark.
            "\ufe56": 0, "\u037e": 0, "\u061f": 0, "\u055e": 0, "\u2047": 0, "\u2048": 0, "\u2049": 0,
            "a?b\uff1fc": 1,
        }.items():
            with self.subTest(text=text):
                self.assertEqual(count_questions(text), expected)

        with self.subTest("every code point once"):
            self.assertEqual(count_questions("".join(map(chr, range(0x110000)))), 1)
        with self.subTest("not re-exported from textkit"):
            self.assertFalse(hasattr(textkit, "count_questions"))


if __name__ == "__main__":
    unittest.main()
