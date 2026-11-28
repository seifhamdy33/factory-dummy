+++
id = 4
tier = 2
spec_commit = "0f4bedd63aacefc69bde24d71d4581365ec6efed"
scope = ["textkit/cli.py", "textkit/__main__.py", "README.md", "tests/test_cli.py", "tests/acceptance/test_4_*"]
locked = ["tests/acceptance/test_4_*"]
flag = "none: a new opt-in entry point; the existing textkit imports are unchanged"
+++
# Spec #4: `python -m textkit` command-line entry point

## Goal
`python -m textkit` exposes the three helpers in `textkit/words.py` as subcommands that read a text file or stdin
and print to stdout. It uses only the stdlib (argparse) and needs no install step.

- `python -m textkit count [FILE]` prints `count_words(<whole text>)`, one integer and a newline.
- `python -m textkit title [FILE]` applies `title_case` to each line. Line breaks are kept and blank lines stay blank.
- `python -m textkit reverse [FILE]` applies `reverse_words` to each line, with the same line handling.
- FILE is optional. If FILE is missing or is `-`, the command reads stdin.
- Files are read as UTF-8.
- If FILE is missing or unreadable, the command prints `textkit: error: <path>: <reason>` on stderr, with no
  traceback, and exits 1.
- Bad usage (no subcommand, unknown subcommand) keeps argparse's usage message and exit code 2.
- Success exits 0.

## Non-goals
- Packaging: no pyproject.toml, no console script, no `pip install`.
- Multiple files per run, globbing, or per-file totals.
- Writing output to a file (no `-o` or in-place mode). Use shell redirection.
- Encoding options (always UTF-8).
- Changes to `count_words`, `title_case` or `reverse_words`.

## Design
- Add `textkit/cli.py` with `main(argv=None) -> int`, using argparse subparsers `count`, `title` and `reverse`,
  each with an optional `file` argument (default `-`).
- Add `textkit/__main__.py`, which contains only `raise SystemExit(main())`.
- Per-line output: for each line of the input (`str.splitlines()`), print `helper(line)`. An empty input prints
  nothing for `title` and `reverse`, and `0` for `count`.
- README: add a short "Command line" section with the three commands.
- Tests: stdlib unittest, following `tests/test_words.py` and `tests/acceptance/test_1_reverse_words.py`. Tests call
  the real CLI with `subprocess` and `sys.executable -m textkit`, using temp files.

## Acceptance checks
Every check runs with `python -m unittest discover -s tests -t . -q`. The acceptance test is
`tests/acceptance/test_4_cli.py`; test `test_<n>_*` covers check n.
1. A file containing `hello big world\n\nfoo bar\n` gives: `count` prints `5`; `title` prints
   `Hello Big World\n\nFoo Bar\n`; `reverse` prints `world big hello\n\nbar foo\n`. Each exits 0.
2. The same text piped on stdin, with `-` and with no FILE, gives the same output as check 1.
3. An empty file gives: `count` prints `0`; `title` and `reverse` print nothing. Each exits 0.
4. A nonexistent path exits 1, has empty stdout, and stderr starts with `textkit: error:` and contains no `Traceback`.
5. `python -m textkit` with no subcommand exits 2.
6. End to end from the repo root: `python -m textkit count README.md` prints the same number as
   `textkit.count_words` on README.md read as UTF-8.
7. `.factory/verify --fast` passes. (Not a unittest, since the suite runs inside it: the build runs it.)
