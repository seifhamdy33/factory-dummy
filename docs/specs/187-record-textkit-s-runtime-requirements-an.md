`+++
`id = 187
`tier = 2
`scope = ["requirements-runtime.txt", "tests/acceptance/test_187_*", "docs/specs/187-record-textkit-s-runtime-requirements-an.md"]
`locked = ["tests/acceptance/test_187_*"]
`spec_commit = "6f8d67cc608b5d87d4f46bafe0e4fd1f13da8399"
`flag = "none: a comment-only manifest has no runtime behavior to gate"
`+++
`## Goal
`Record that textkit has no runtime dependencies in a dependency manifest, \`requirements-runtime.txt\`, at the repo
`root. Slice 1 of 2 of #186. It is T2 because \`requirements*.txt\` is a dependency manifest; it adds no dependency.
`
`## Non-goals
`- No dependency, and no install step in CI, \`.factory/verify\` or the docs.
`- No \`count_digit_chars\` and no other change under \`textkit/\`: that is slice 2 (#188).
`
`## Behavior (examples, inputs → outputs)
`- The file's bytes are exactly \`# textkit has no runtime dependencies\` plus one final newline (LF).
`- A BOM, a CRLF line ending, a second line, or a missing or extra final newline is wrong.
`
`## Acceptance checks
`- AC1: \`requirements-runtime.txt\` at the repo root holds exactly those bytes →
`  \`python -m unittest tests.acceptance.test_187_runtime_requirements\`
`- AC2: the whole suite passes → \`.factory/verify --full\`
`
`## Constraints / interfaces touched
`\`.gitattributes\` (\`* text=auto eol=lf\`) already keeps LF on every checkout, so it needs no change. The acceptance
`test is the "test that reads the file"; no other test is needed.
`
`## Open doubts (agent fills; owner answers inline)
`None. The owner agreed the \`Done when:\` line by approving the slices on #186.
`
`## Risks and rollback
`Nothing reads the file, so the risk is negligible. Rollback: revert the PR's commit.
