def count_words(text: str) -> int:
    """Number of whitespace-separated words in text."""
    return len(text.split())


def title_case(text: str) -> str:
    """Capitalize the first letter of each word and lower-case the rest."""
    return " ".join(w[:1].upper() + w[1:].lower() for w in text.split())


def reverse_words(text: str) -> str:
    """Words of text in reverse order, joined with single spaces."""
    return " ".join(reversed(text.split()))


def vowel_count(text: str) -> int:
    """Number of vowels (a, e, i, o, u, either case) in text."""
    return sum(1 for c in text.lower() if c in "aeiou")
