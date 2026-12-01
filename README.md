# factory-dummy

A throwaway repo for testing [factory-core](https://github.com/seifhamdy33/factory-core), including its slices and merge queue. Nothing here is used anywhere.

Well tested and written in pure Python,
`textkit` is a tiny helper package for plain text. Run the tests with:

```sh
python -m unittest discover -s tests -t . -q
```

## Development
Run the tests with `python -m unittest discover -s tests -t .`.

In its first run, the factory onboarding recorded a mutation score of 77% (cosmic-ray) for the whole package as it was
then (`__init__.py` and `words.py`), which allows T1 auto-merge.

Spike note: this line belongs to a merge queue check.
Spike note: this line belongs to a conflict check.

<!-- rollback check nudge (factory-core D30): moves master while update_branches = false -->
