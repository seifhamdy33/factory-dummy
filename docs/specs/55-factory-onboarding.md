+++
id = 55
tier = 3
scope = [".github/workflows/factory.yml", ".github/workflows/factory-merger.yml", ".github/workflows/factory-agent.yml", "docs/specs/55-factory-onboarding.md"]
locked = []
spec_commit = ""
flag = "none: setup"
+++
## Goal
Bring this repo's onboarding up to date with factory-core main. Move every pinned core SHA to `181d5db`
(`git ls-remote https://github.com/seifhamdy33/factory-core.git HEAD`, Phase 3, #13):
- `factory.yml` gates action: `6cdc811` → `181d5db`
- `factory-merger.yml` merge action: `58f3f84` → `181d5db` (#52 meant to move it but only changed `workflows:`)
- `factory-agent.yml` fx checkout: `6cdc811` → `181d5db`

With this pin the merger enforces the recorded `[mutation]` score as a cap on `auto_merge_ceiling` (D26). The score
is 77% (≥ 60), so the cap is T1, the same as the configured ceiling.

## Non-goals
- No change to `.factory/config.toml`, `.factory/verify`, `ci.yml`, `CLAUDE.md` or labels: each already matches what
  the current `/factory:onboard` asks for.
- No new mutation sample: `[mutation]` was recorded on 2026-11-28 and no source module has changed since.
- No change to the merger's `workflows:` list (`factory`, `ci`, `Claude Code` are still every workflow that runs on PRs).

## Behavior (examples, inputs → outputs)
- A T1 PR with green checks and an open, ready state: the merger merges it, and its reason reads
  `T1 <= auto_merge_ceiling T1`.
- If `[mutation] score` were below 40, the merger would refuse every PR ("no auto-merge (mutation score below 40%)").

## Acceptance checks
- AC1: the repo's checks pass → `.factory/verify --fast`

## Constraints / interfaces touched
Gate files under `.github/workflows/` (always T3). The pinned core SHA must exist on factory-core's default branch.

## Open doubts (agent fills; owner answers inline)
None.

## Design and threats (T3)
Every pin is a full commit SHA on core's default branch, not a tag or branch, so a later push to core can't change
the gates, the merger or `fx`. One reference stays unpinned, as the core template writes it: `factory-agent.yml`'s
`plugin_marketplaces` loads the `factory` plugin (skills and prompts) from core's default branch, so agent sessions
follow core main while their `fx` stays at this pin. That job starts only for the repo owner. `factory.yml` runs on `pull_request_target` and `factory-merger.yml` on `workflow_run`, so both come
from the default branch and a PR can't change its own gates. Between `6cdc811` and `181d5db`, core changed
`ci/merger.py` (the mutation cap), added `metrics/report.py`, and touched docs, tests and the plugin. The gates action
(`ci/action.yml`, `gates.py`, `integrity.py`, `tier.py`) did not change.

## Risks and rollback
Risk: the merger now enforces the mutation cap. With the score at 77% it changes nothing today. Rollback: revert
this PR's commit, which restores the old pins.
