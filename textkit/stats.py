from textkit.words import count_words


def word_count(text: str) -> int:
    """Number of whitespace-separated words in text; the same as textkit.count_words."""
    return count_words(text)


def char_count(text: str) -> int:
    """Number of characters in text, every character counted, whitespace included."""
    return len(text)


def longest_word(text: str) -> str:
    """The longest whitespace-separated word in text; the first wins a tie, "" when text is blank."""
    return max(text.split(), key=len, default="")


def shortest_word(text: str) -> str:
    """The shortest whitespace-separated word in text; the first wins a tie, "" when text is blank."""
    return min(text.split(), key=len, default="")


def average_word_length(text: str) -> float:
    """Mean length of the whitespace-separated words in text, as a float; 0.0 when text is blank."""
    words = text.split()
    return sum(map(len, words)) / len(words) if words else 0.0


def count_spaces(text: str) -> int:
    """Number of space characters (U+0020) in text; other whitespace doesn't count."""
    return text.count(" ")


def count_tabs(text: str) -> int:
    """Number of tab characters (U+0009) in text; other whitespace doesn't count."""
    return text.count("\t")


def count_commas(text: str) -> int:
    """Number of comma characters (U+002C) in text; other punctuation and other Unicode commas don't count."""
    return text.count(",")
