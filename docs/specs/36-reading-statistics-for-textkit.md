+++
id = 36
tier = 2
spec_commit = "7151b9a3c111512d98e4bb8b028b8bd4ef356b74"
scope = ["textkit/stats.py", "textkit/__init__.py", "tests/acceptance/test_36_*", "README.md"]
locked = ["tests/acceptance/test_36_*"]
flag = "none: new additive library function, no runtime behavior changed"
+++

## Goal
`textkit.reading_stats(text: str) -> ReadingStats`, a frozen dataclass with `sentences: int`, `words: int`, `avg_words_per_sentence: float`, defined in new `textkit/stats.py` and exported from `textkit/__init__.py` (`reading_stats`, `ReadingStats`).

- Sentences: split on runs of `.`, `!`, `?` followed by whitespace or end of text. No abbreviation or decimal handling ("Dr." is a boundary). Only non-empty segments count.
- Words: whitespace-separated tokens containing at least one letter or digit (`str.split()` approach from `words.py`).
- Average: `words / sentences` rounded to 2 decimals.
- Empty text or no sentences: `ReadingStats(0, 0, 0.0)`; no exception.

## Non-goals
- No CLI, syllable counts, or readability scores.
- No abbreviation, decimal or ellipsis-aware splitting.
- No third-party dependencies.

## Acceptance checks
Tests live in `tests/acceptance/test_36_reading_stats.py`.
1. basic: `"Hi there. How are you?"` == `ReadingStats(2, 5, 2.5)`.
2. empty: `""` and whitespace-only give `ReadingStats(0, 0, 0.0)`.
3. punctuation: `"Wait... what?! Yes."` is 3 sentences; `"--"` is not a word.
4. rounding: 10 words over 3 sentences gives `3.33`.
5. export: `from textkit import reading_stats, ReadingStats` works; `ReadingStats` is frozen.
6. `python3 -m unittest discover -s tests -t .` passes, existing tests included.
