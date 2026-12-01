import unittest

from textkit.marks import count_digit_chars, count_exclamations, count_full_stops, count_questions


class CountQuestions(unittest.TestCase):
    def test_no_question_marks(self):
        for text in ("", " \t\n", "abc", "a!b."):
            with self.subTest(text=text):
                self.assertEqual(count_questions(text), 0)

    def test_every_question_mark_counts(self):
        for text, expected in {"?": 1, "???": 3, "a?b??": 3, "?a": 1, "who?\nwhat? why?": 3}.items():
            with self.subTest(text=text):
                self.assertEqual(count_questions(text), expected)

    def test_other_unicode_question_marks_do_not_count(self):
        self.assertEqual(count_questions("\uff1f\u00bf\u203d\u061f\u037e"), 0)
        self.assertEqual(count_questions("a?b\uff1fc"), 1)


class CountExclamations(unittest.TestCase):
    def test_no_exclamation_marks(self):
        for text in ("", " \t\n", "abc", "a?b."):
            with self.subTest(text=text):
                self.assertEqual(count_exclamations(text), 0)

    def test_every_exclamation_mark_counts(self):
        for text, expected in {"!": 1, "!!!": 3, "a!b!!": 3, "!a": 1, "hey!\nstop! now!": 3}.items():
            with self.subTest(text=text):
                self.assertEqual(count_exclamations(text), expected)

    def test_other_unicode_exclamation_marks_do_not_count(self):
        self.assertEqual(count_exclamations("\uff01\u00a1\u203c\u01c3\u203d"), 0)
        self.assertEqual(count_exclamations("a!b\uff01c"), 1)


class CountFullStops(unittest.TestCase):
    def test_no_full_stops(self):
        for text in ("", " \t\n", "abc", "a?b!"):
            with self.subTest(text=text):
                self.assertEqual(count_full_stops(text), 0)

    def test_every_full_stop_counts(self):
        for text, expected in {".": 1, "...": 3, "a.b...": 4, ".a": 1, "Stop.\nGo. Now.": 3}.items():
            with self.subTest(text=text):
                self.assertEqual(count_full_stops(text), expected)

    def test_other_unicode_full_stops_do_not_count(self):
        self.assertEqual(count_full_stops("\uff0e\u3002\u2026\u2024\u00b7"), 0)
        self.assertEqual(count_full_stops("a.b\uff0ec"), 1)


class CountDigitChars(unittest.TestCase):
    def test_no_digits(self):
        for text in ("", " \t\n", "abc", "/:+-.,"):
            with self.subTest(text=text):
                self.assertEqual(count_digit_chars(text), 0)

    def test_every_digit_counts(self):
        for text, expected in {"0": 1, "0123456789": 10, "777": 3, "a1b22": 3, "1a": 1, "1\n2 3.4": 4}.items():
            with self.subTest(text=text):
                self.assertEqual(count_digit_chars(text), expected)

    def test_other_unicode_digits_count_decimal_or_not(self):
        for text, expected in {
            "\u0663": 1, "\u0967": 1, "\uff15": 1, "\U0001d7ce": 1,  # decimals
            "\u00b2": 1, "\u2082": 1, "\u2460": 1, "\u2488": 1,  # digits that are not decimals
            "\u00b2\u0663": 2,
        }.items():
            with self.subTest(text=text):
                self.assertEqual(count_digit_chars(text), expected)

    def test_other_numeric_characters_do_not_count(self):
        for text in ("\u00bd", "\u2167", "\u4e00", "\u2469", "\u00bd\u2167"):
            with self.subTest(text=text):
                self.assertEqual(count_digit_chars(text), 0)


if __name__ == "__main__":
    unittest.main()
