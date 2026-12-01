def count_words(text: str) -> int:
    """Number of whitespace-separated words in text."""
    return len(text.split())


def count_unique_words(text: str) -> int:
    """Number of distinct whitespace-separated words in text, compared case-sensitively; 0 when text is blank."""
    return len(set(text.split()))


def count_long_words(text: str, n: int) -> int:
    """Number of whitespace-separated words in text longer than n characters; 0 when text is blank."""
    return sum(len(w) > n for w in text.split())


def count_short_words(text: str, n: int) -> int:
    """Number of whitespace-separated words in text shorter than n characters; 0 when text is blank."""
    return sum(len(w) < n for w in text.split())


def count_lower_words(text: str) -> int:
    """Number of whitespace-separated words in text that are lower-case, as in str.islower; 0 when text is blank."""
    return sum(w.islower() for w in text.split())


def title_case(text: str) -> str:
    """Capitalize the first letter of each word and lower-case the rest."""
    return " ".join(w[:1].upper() + w[1:].lower() for w in text.split())


def reverse_words(text: str) -> str:
    """Words of text in reverse order, joined with single spaces."""
    return " ".join(reversed(text.split()))


def truncate_words(text: str, n: int) -> str:
    """The first n words of text, joined with single spaces; "" when n <= 0."""
    if n <= 0:
        return ""
    words = text.split()
    if n >= len(words):
        return " ".join(words)
    return " ".join(words[:n])


def first_word(text: str) -> str:
    """The first whitespace-separated word of text; "" when text is blank."""
    words = text.split()
    return words[0] if words else ""


def last_word(text: str) -> str:
    """The last whitespace-separated word of text; "" when text is blank."""
    words = text.split()
    return words[-1] if words else ""


def shout(text: str) -> str:
    """text upper-cased."""
    return text.upper()


def whisper(text: str) -> str:
    """text lower-cased."""
    return text.lower()


def swap_case(text: str) -> str:
    """text with the case of every letter swapped, as str.swapcase does."""
    return text.swapcase()
