+++
id = 15
tier = 3
scope = [".github/workflows/tests.yml", "tests/acceptance/test_15_*"]
locked = ["tests/acceptance/test_15_*"]
spec_commit = "18e1f066f4c6839f6027235a0e6c7ef8dc627bec"
flag = "none: a new CI workflow; rollback is deleting the file, and the check isn't required"
+++
## Goal
Add `.github/workflows/tests.yml`: one job, `tests`, on `ubuntu-latest` with Python 3.13, that checks out the code and runs the README's test command (`python -m unittest discover -s tests -t . -q`), which covers `tests/` including `tests/acceptance/`. It triggers on `pull_request` (targeting master) and on `push` to master. The job fails when any test fails.

## Non-goals
- (Success-test edit) No caching of pip downloads.
- No Python-version or OS matrix (3.13 on ubuntu only).
- No coverage, linting, type checking, or caching.
- No new dependencies; tests stay stdlib `unittest`.
- No changes to `.github/workflows/factory.yml`, `.factory/`, or branch protection / required-check settings (making the check required is an owner action outside the repo).
- No changes to textkit code or the existing tests.

## Behavior
- PR opened/updated against master → `tests` job runs and passes on the current tree.
- PR that breaks a test → `tests` job fails (non-zero exit from unittest).
- Push to master (e.g. a merge) → `tests` job runs on master.
- Push to any other branch without a PR → no run.

## Acceptance checks
- AC1: the workflow file exists and is shaped as specified: triggers are `pull_request` and `push` with `branches: [master]`; no `pull_request_target`; top-level `permissions` is `contents: read` only; every `uses:` is pinned to a 40-hex commit SHA; `actions/checkout` sets `persist-credentials: false`; a `timeout-minutes` is set; Python is `3.13`; the run step is exactly `python -m unittest discover -s tests -t . -q`. → `tests/acceptance/test_15_tests_workflow.py` (stdlib-only text checks of the file), run via `python -m unittest discover -s tests -t . -q`
- AC2: the full local suite still passes with the new acceptance test included. → `python -m unittest discover -s tests -t . -q`
- AC3: end to end, the workflow runs on the PR that adds it and succeeds. → `gh pr checks <pr> --required=false` shows `tests` as pass (or `gh run list --workflow tests.yml --branch <branch> --json conclusion --jq '.[0].conclusion'` prints `success`)

## Constraints / interfaces touched
- New file only: `.github/workflows/tests.yml` (plus its acceptance test).
- Follow the pinning style of `.github/workflows/factory.yml`: full commit SHA with a `# vX.Y.Z` comment. Resolve SHAs for `actions/checkout` and `actions/setup-python` from their current release tags at build time.

## Design and threats (T3)
- Uses `pull_request`, not `pull_request_target`: PR code runs, so it must run with no secrets and a read-only token. Fork PRs get a read-only token and no secrets by default under `pull_request`.
- `permissions: contents: read` at the top level; no job widens it. No `secrets.*` referenced anywhere.
- `persist-credentials: false` on checkout so the token isn't left in `.git/config` for test code to read.
- SHA-pinned third-party actions to avoid tag-moving supply-chain attacks.
- `timeout-minutes` (e.g. 5) bounds runaway jobs.
- `concurrency` keyed on the ref with `cancel-in-progress: true` for PRs is allowed but optional.
- The new workflow does not interact with the factory gates in `factory.yml` (different trigger, no shared outputs).

## Risks and rollback
- Risk: the check fails for environmental reasons (e.g. setup-python can't provide 3.13) and blocks nothing, since it isn't a required check. Low impact.
- Rollback: revert the PR (or delete `.github/workflows/tests.yml`). No state, secrets, or settings to undo.
