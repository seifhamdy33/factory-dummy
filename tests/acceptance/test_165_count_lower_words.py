import unittest


class CountLowerWordsAcceptance(unittest.TestCase):
    def test_count_lower_words(self):
        from textkit.words import count_lower_words

        for text, expected in {
            # Blank text counts 0.
            "": 0, " ": 0, "   ": 0, " \t\r\n ": 0, " 　": 0,
            # Every letter of the word is lower-case: one capital anywhere excludes that word, and only that word.
            "hello": 1, "HELLO": 0, "Hello": 0, "hellO": 0, "heLlo": 0, "a": 1, "A": 0, "one two three": 3,
            "One two three": 2, "one Two three": 2, "one two Three": 2, "ONE TWO": 0, "ONE two THREE": 1,
            # A word counts each time it occurs.
            "a a a": 3, "a A a": 2,
            # As in str.islower, digits and punctuation don't exclude a word, but a word needs a cased character.
            "don't": 1, "end.": 1, "well-known": 1, "Well-Known": 0, "well-Known": 0, "abc123": 1, "ABC123": 0, "_x": 1,
            "(a)": 1, "(A)": 0, "123": 0, "...": 0, "- a 1 B": 1, "\U0001f600": 0, "a\U0001f600": 1,
            # Any run of whitespace separates words, Unicode included, as in textkit.count_words.
            "  one\ttwo\nThree  four ": 3, "a\r\nb": 2, "a B": 1, "a　b": 2, "a b\x0bC\x0cd\x1ce": 4,
            # A zero-width space or a NUL isn't whitespace, so it doesn't end a word.
            "a​b": 1, "a​B": 0, "a\x00B": 0,
            # Lower-case is Unicode's, not only a-z: accents, sharp s, Greek, Cyrillic, letters without an upper case.
            "été": 1, "Été": 0, "é": 1, "straße": 1, "αβ": 1, "Αβ": 0,
            "да": 1, "Да": 0, "ª": 1, "ĸ": 1,
            # Title-case characters aren't lower-case; uncased letters neither count nor exclude a word.
            "ǅ": 0, "aǅ": 0, "中文": 0, "a中": 1, "A中": 0,
        }.items():
            with self.subTest(text=text):
                self.assertEqual(count_lower_words(text), expected)


if __name__ == "__main__":
    unittest.main()
