import unittest


class SwapCaseAcceptance(unittest.TestCase):
    def test_swap_case(self):
        from textkit.words import swap_case

        for text, expected in {
            "": "",
            # Each letter swaps independently, in both directions.
            "a": "A", "A": "a", "Hello World": "hELLO wORLD", "hELLO": "Hello", "ABC": "abc", "abc": "ABC",
            # Letters with no other case, digits and punctuation are unchanged.
            "123 -_!?": "123 -_!?", "a1B2": "A1b2", "漢字": "漢字",
            # Whitespace is kept exactly: the words are not split and rejoined.
            "  one\tTWO\n\nThree  ": "  ONE\ttwo\n\ntHREE  ", " \t\n ": " \t\n ",
            # Every letter, not only ASCII.
            "éÉ": "Éé", "жЖ": "Жж",
            # str.swapcase's own full case mapping: sharp s expands, and a word-final capital sigma becomes final sigma.
            "straße": "STRASSE", "ΟΣ": "ος",
        }.items():
            with self.subTest(text=text):
                self.assertEqual(swap_case(text), expected)


if __name__ == "__main__":
    unittest.main()
