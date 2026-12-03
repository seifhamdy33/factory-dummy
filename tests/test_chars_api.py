import inspect
import unittest

from textkit import chars


class CharsApi(unittest.TestCase):
    def test_public_functions(self):
        public = {name for name, fn in inspect.getmembers(chars, lambda m: inspect.isfunction(inspect.unwrap(m)))
                  if fn.__module__ == chars.__name__ and not name.startswith("_")}
        self.assertEqual(public, {"count_digits", "count_digits_ascii", "count_letters", "count_lower", "count_upper", "count_vowels"})
