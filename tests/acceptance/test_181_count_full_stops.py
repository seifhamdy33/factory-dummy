import unittest


class CountFullStopsAcceptance(unittest.TestCase):
    def test_count_full_stops(self):
        import textkit
        from textkit.marks import count_full_stops

        for text, expected in {
            # The issue's own examples.
            "a.b...": 4, "a?b!": 0, "．。…": 0, "": 0,
            # Text with no full stops counts 0.
            "abc": 0, " \t\n": 0,
            # Every full stop counts, repeats included, wherever it is and whatever it means there.
            ".": 1, "...": 3, "a.b": 1, ".a": 1, "a.": 1, "..a..b.": 5, "Stop.\nGo. Now.": 3, "3.14": 1, "e.g.": 2,
            # Other ASCII punctuation doesn't count, nor do the neighbours of U+002E ("-" and "/").
            "?": 0, "!": 0, ";": 0, ":": 0, ",": 0, "-": 0, "/": 0, "-./": 1,
            # Nor do other Unicode full stops and dots: small, halfwidth ideographic, Arabic, Armenian, devanagari
            # danda, middle dot, one and two dot leaders, digit one full stop, combining dot above.
            "﹒": 0, "｡": 0, "۔": 0, "։": 0, "।": 0, "·": 0, "․": 0, "‥": 0,
            "⒈": 0, "̇": 0,
            "a.b．c": 1,
        }.items():
            with self.subTest(text=text):
                self.assertEqual(count_full_stops(text), expected)

        with self.subTest("every code point once"):
            self.assertEqual(count_full_stops("".join(map(chr, range(0x110000)))), 1)
        with self.subTest("not re-exported from textkit"):
            self.assertFalse(hasattr(textkit, "count_full_stops"))


if __name__ == "__main__":
    unittest.main()
