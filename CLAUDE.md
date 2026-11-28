# factory-dummy

- Checks: `.factory/verify --fast` before a commit, `.factory/verify --full` before a PR (both run the unittest suite).
- Tests directly: `python -m unittest discover -s tests -t . -q` (stdlib only; no install step).
- CI (`.github/workflows/ci.yml`) runs the same suite under `coverage` and uploads `lcov.info` for the factory merger.
