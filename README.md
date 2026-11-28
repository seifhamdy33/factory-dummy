# factory-dummy

A throwaway repo for testing [factory-core](https://github.com/seifhamdy33/factory-core). Nothing here is used anywhere.

`textkit` is a tiny text-helper package. Run the tests with:

```sh
python -m unittest discover -s tests -t . -q
```

## Command line

From the repo root, with no install step. FILE is read as UTF-8; leave it out, or pass `-`, to read stdin.

```sh
python -m textkit count [FILE]     # number of words in the whole text
python -m textkit title [FILE]     # title-case each line
python -m textkit reverse [FILE]   # reverse the words of each line
```
