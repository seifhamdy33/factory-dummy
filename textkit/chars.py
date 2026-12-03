from textkit.stats import count_spaces


def count_digits(text: str) -> int:
    """Number of characters in text that are decimal digits (str.isdecimal), "" counting 0."""
    return sum(1 for ch in text if ch.isdecimal())


def count_letters(text: str) -> int:
    """Number of characters in text that are letters (str.isalpha), "" counting 0."""
    return sum(1 for ch in text if ch.isalpha())


def count_digits_ascii(text: str) -> int:
    """Number of characters in text that are ASCII digits (0-9), "" counting 0."""
    return sum(1 for ch in text if ch in "0123456789")


def count_upper(text: str) -> int:
    """Number of characters in text that are upper-case letters (str.isupper), "" counting 0."""
    return sum(1 for ch in text if ch.isupper())


def count_vowels(text: str) -> int:
    """Number of characters in text that are ASCII vowels (a e i o u, either case), "" counting 0."""
    return sum(1 for ch in text if ch in "aeiouAEIOU")


def count_lower(text: str) -> int:
    """Number of characters in text that are lower-case letters (str.islower), "" counting 0."""
    return sum(1 for ch in text if ch.islower())
