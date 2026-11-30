import unittest


class CountLettersAcceptance(unittest.TestCase):
    def test_count_letters(self):
        from textkit.chars import count_letters

        for text, expected in {
            # No letters counts 0.
            "": 0, " \t\n ": 0, "123": 0, "_-.,!?'": 0,
            # Every letter counts, in either case, repeated or not.
            "a": 1, "Z": 1, "aA": 2, "aaa": 3, "hello": 5,
            # Only the letters of a mixed text count.
            "a1b22": 2, "Hello, World!": 10, "don't": 4, "snake_case": 9, " a b ": 2,
            # Letters are str.isalpha: any script, not only ASCII.
            "é": 1, "ß": 1, "中文": 2, "ª": 1,
            # Characters, not graphemes: a combining accent is not a letter.
            "é": 1,
            # Digits and numerals of any script are not letters.
            "٣": 0, "²": 0, "Ⅷ": 0,
        }.items():
            with self.subTest(text=text):
                self.assertEqual(count_letters(text), expected)


if __name__ == "__main__":
    unittest.main()
