def count_questions(text: str) -> int:
    """Number of question mark characters (U+003F) in text; other Unicode question marks don't count."""
    return text.count("?")


def count_exclamations(text: str) -> int:
    """Number of exclamation mark characters (U+0021) in text; other Unicode exclamation marks don't count."""
    return text.count("!")
