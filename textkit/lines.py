def line_count(text: str) -> int:
    """Number of lines in text, as in str.splitlines: a final line break adds no line, "" counting 0."""
    return len(text.splitlines())
