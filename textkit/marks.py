def count_questions(text: str) -> int:
    """Number of question mark characters (U+003F) in text; other Unicode question marks don't count."""
    return text.count("?")
