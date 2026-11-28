+++
id = 36
tier = 2
spec_commit = "205609f6d5b97724b28a9d21bb5c66f9687b3e51"
scope = ["textkit/stats.py", "textkit/__init__.py", "tests/test_stats.py", "tests/acceptance/test_36_*", "README.md"]
locked = ["tests/acceptance/test_36_*"]
flag = "none: purely additive new function; no existing behavior changes, so there is nothing to switch off"
+++
# Reading statistics for textkit (#36)

## Goal
`textkit.reading_stats(text: str) -> ReadingStats` gives callers simple reading statistics from one call.
`ReadingStats` is a frozen dataclass with `sentences: int`, `words: int` and `avg_words_per_sentence: float`.
Both are defined in a new module, `textkit/stats.py`, and exported from `textkit/__init__.py` (including `__all__`).

- Sentences: split on runs of `.`, `!`, `?` followed by whitespace or the end of the text. There is no
  abbreviation or decimal handling, so "Dr." counts as a boundary. Only non-empty segments count.
- Words: whitespace-separated tokens that contain at least one letter or digit. Reuse the `str.split()`
  approach from `textkit/words.py`.
- Average: `words / sentences`, rounded to 2 decimals.
- Empty text or no sentences: return `ReadingStats(0, 0, 0.0)` without raising.

## Non-goals
- No CLI, no syllable counts, no Flesch or other readability scores.
- No abbreviation-, decimal- or ellipsis-aware sentence splitting.
- No third-party dependencies (stdlib only).

## Acceptance checks
The tests are in `tests/acceptance/test_36_reading_stats.py` (locked).
1. `python -m unittest tests.acceptance.test_36_reading_stats -k basic`: `reading_stats("Hi there. How are you?")`
   == `ReadingStats(2, 5, 2.5)`.
2. `python -m unittest tests.acceptance.test_36_reading_stats -k empty`: `""`, `"   "` and `" \t\n "` give
   `ReadingStats(0, 0, 0.0)`.
3. `python -m unittest tests.acceptance.test_36_reading_stats -k punctuation`: `"Wait... what?! Yes."` gives
   3 sentences, and `"Stop -- now."` gives 2 words (`--` is not a word).
4. `python -m unittest tests.acceptance.test_36_reading_stats -k rounding`:
   `"One two three. Four five six. Seven eight nine ten."` gives `ReadingStats(3, 10, 3.33)`.
5. `python -m unittest tests.acceptance.test_36_reading_stats -k export`: `from textkit import reading_stats,
   ReadingStats` works, the result is a `ReadingStats`, and assigning a field raises
   `dataclasses.FrozenInstanceError`.
6. `python -m unittest discover -s tests -t .`: the existing tests still pass.

## Notes
- The issue's agreed spec named the test module `tests.test_stats`. The acceptance tests live at the repo's
  `acceptance_glob` instead, with the same `-k` names. The build may add unit tests in `tests/test_stats.py`.
