from textkit.words import count_words


def word_count(text: str) -> int:
    """Number of whitespace-separated words in text; the same as textkit.count_words."""
    return count_words(text)
