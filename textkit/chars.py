def count_digits(text: str) -> int:
    """Number of characters in text that are decimal digits (str.isdecimal), "" counting 0."""
    return sum(1 for ch in text if ch.isdecimal())
