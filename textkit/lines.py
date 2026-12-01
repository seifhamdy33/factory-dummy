def line_count(text: str) -> int:
    """Number of lines in text, as in str.splitlines: a final line break adds no line, "" counting 0."""
    return len(text.splitlines())


def blank_line_count(text: str) -> int:
    """Number of lines in text, as in str.splitlines, that are empty or only whitespace, as in str.isspace."""
    return sum(not line.strip() for line in text.splitlines())


def longest_line(text: str) -> str:
    """Longest line of text by len(), lines as in str.splitlines: the first if several tie, "" if there are none."""
    return max(text.splitlines(), key=len, default="")


def shortest_line(text: str) -> int:
    """Length by len() of the shortest line of text, lines as in str.splitlines: 0 if there are none."""
    return min(map(len, text.splitlines()), default=0)


def count_long_lines(text: str, n: int) -> int:
    """Number of lines in text, as in str.splitlines, longer than n characters by len(); 0 if there are none."""
    return sum(len(line) > n for line in text.splitlines())
