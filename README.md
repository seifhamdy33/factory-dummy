# factory-dummy

A throwaway repo for testing [factory-core](https://github.com/seifhamdy33/factory-core). Nothing here is used anywhere.

`textkit` is a tiny text-helper package. Run the tests with:

```sh
python -m unittest discover -s tests -t . -q
```

`textkit.reading_stats(text)` returns a frozen `ReadingStats(sentences, words, avg_words_per_sentence)`:

```python
>>> from textkit import reading_stats
>>> reading_stats("Hi there. How are you?")
ReadingStats(sentences=2, words=5, avg_words_per_sentence=2.5)
```

Sentences end at a run of `.`, `!` or `?` followed by whitespace or the end of the text (so "Dr." ends one);
words are whitespace-separated tokens with at least one letter or digit.
