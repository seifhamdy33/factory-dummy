import unittest


class CountExclamationsAcceptance(unittest.TestCase):
    def test_count_exclamations(self):
        import textkit
        from textkit.marks import count_exclamations

        for text, expected in {
            # The issue's own examples.
            "a!b!!": 3, "a?b.": 0, "！¡‼": 0, "": 0,
            # Text with no exclamation marks counts 0.
            "abc": 0, " \t\n": 0,
            # Every exclamation mark counts, repeats included, wherever it is.
            "!": 1, "!!!": 3, "a!b": 1, "!a": 1, "a!": 1, "!!a!!b!": 5, "hey!\nstop! now!": 3, "?!?!": 2,
            # Other ASCII punctuation doesn't count, nor do the neighbours of U+0021 (space and '"').
            "?": 0, ".": 0, ";": 0, ",": 0, " ": 0, '"': 0, ' !"': 1,
            # Nor do other Unicode exclamation marks: small, presentation form, Armenian, retroflex click, interrobang,
            # with a question mark, heavy.
            "﹗": 0, "︕": 0, "՜": 0, "ǃ": 0, "‽": 0, "⁈": 0, "⁉": 0, "❗": 0,
            "a!b！c": 1,
        }.items():
            with self.subTest(text=text):
                self.assertEqual(count_exclamations(text), expected)

        with self.subTest("every code point once"):
            self.assertEqual(count_exclamations("".join(map(chr, range(0x110000)))), 1)
        with self.subTest("not re-exported from textkit"):
            self.assertFalse(hasattr(textkit, "count_exclamations"))


if __name__ == "__main__":
    unittest.main()
