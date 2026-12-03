+++
id = 195
tier = 2
scope = ["textkit/chars.py", "tests/test_chars_api.py", "tests/acceptance/test_195_*", "docs/specs/195-add-count-vowels-text-to-textkit-chars.md"]
locked = ["tests/acceptance/test_195_*"]
spec_commit = "38c273a35693c8d87887ce73f307bdf9e5f79d80"
flag = "none: a pure new function nothing calls yet has no behavior to gate"
+++
## Goal
Add `count_vowels(text: str) -> int` to `textkit/chars.py`. It counts characters in `a e i o u` and `A E I O U` only
(plain ASCII, as `count_digits_ascii` does), and returns 0 for "". Update the public-function pin in
`tests/test_chars_api.py` to include `count_vowels`.

## Non-goals
- Accented vowels (é, ü, ...) and `y` are not counted.
- No re-export from `textkit/__init__.py`.
- No other module or function changes; no docs changes.

## Behavior (examples, inputs → outputs)
- "" → 0; "aeiouAEIOU" → 10; "rhythm" → 0; "y" → 0; "éü" → 0; "Hello, World" → 3.

## Acceptance checks
- AC1: `count_vowels` returns those counts →
  `python -m unittest tests.acceptance.test_195_count_vowels`
- AC2: the pin in `tests/test_chars_api.py` lists `count_vowels` and passes →
  `python -m unittest tests.test_chars_api tests.acceptance.test_195_count_vowels`
- AC3: the whole suite passes → `.factory/verify --full`

## Constraints / interfaces touched
Public API of `textkit.chars` grows by one function. Acceptance test #133 checks the pin against chars.py, so the pin
must match exactly.

## Open doubts (agent fills; owner answers inline)
None. The owner agreed the spec in the issue body.

## Risks and rollback
Negligible: nothing calls the function yet. Rollback: revert the PR's commit.
