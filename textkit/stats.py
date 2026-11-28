import re
from dataclasses import dataclass

# A run of . ! ? that is followed by whitespace or the end of the text ends a sentence.
_SENTENCE_END = re.compile(r"[.!?]+(?=\s|\Z)")


@dataclass(frozen=True)
class ReadingStats:
    sentences: int
    words: int
    avg_words_per_sentence: float


def reading_stats(text: str) -> ReadingStats:
    """Sentence count, word count and average words per sentence (rounded to 2 decimals) of text."""
    sentences = sum(1 for segment in _SENTENCE_END.split(text) if segment.strip())
    if sentences == 0:
        return ReadingStats(0, 0, 0.0)
    words = sum(1 for token in text.split() if any(c.isalnum() for c in token))
    return ReadingStats(sentences, words, round(words / sentences, 2))
