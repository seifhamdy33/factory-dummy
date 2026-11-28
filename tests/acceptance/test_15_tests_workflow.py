"""Acceptance check for issue #15 (AC1): .github/workflows/tests.yml runs the unit tests on PRs and master pushes.

Stdlib-only text checks of the workflow file; no YAML parser. AC2 is the full suite passing with this file in it,
and AC3 (the workflow succeeding on its own PR) is checked with `gh pr checks`, outside this test.
"""
import re
import unittest
from pathlib import Path

WORKFLOW = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "tests.yml"
TEST_COMMAND = "python -m unittest discover -s tests -t . -q"
SHA_PINNED = re.compile(r"^[\w.-]+/[\w.-]+(?:/[\w./-]+)?@[0-9a-f]{40}$")


def _strip_comment(line):
    # Good enough for this file: no '#' inside quoted values.
    return re.sub(r"\s+#.*$", "", line).rstrip()


def _indent(line):
    return len(line) - len(line.lstrip(" "))


def _lines(text):
    return [_strip_comment(line) for line in text.splitlines() if line.strip() and not line.lstrip().startswith("#")]


def _block(lines, key, indent):
    """Lines nested under `key:` at the given indent, or None. A one-line `key: value` is returned as [value]."""
    pattern = re.compile(r"^ {%d}[\"']?%s[\"']?:(.*)$" % (indent, re.escape(key)))
    for i, line in enumerate(lines):
        m = pattern.match(line)
        if not m:
            continue
        if m.group(1).strip():
            return [m.group(1).strip()]
        body = []
        for nxt in lines[i + 1:]:
            if _indent(nxt) <= indent:
                break
            body.append(nxt)
        return body
    return None


def _keys(body):
    if not body:
        return []
    base = min(_indent(line) for line in body)
    return [line.strip().split(":", 1)[0].strip("\"'") for line in body if _indent(line) == base and ":" in line]


def _steps(lines):
    start = next((i for i, line in enumerate(lines) if line.strip() == "steps:"), None)
    if start is None:
        return []
    steps, dash = [], None
    for line in lines[start + 1:]:
        if dash is None:
            dash = _indent(line)
        if _indent(line) < dash or (_indent(line) == dash and not line.lstrip().startswith("- ")):
            break
        if _indent(line) == dash:
            steps.append([line.replace("- ", "  ", 1)])
        else:
            steps[-1].append(line)
    return ["\n".join(step) for step in steps]


class TestsWorkflowAcceptance(unittest.TestCase):
    def lines(self):
        self.assertTrue(WORKFLOW.is_file(), f"missing workflow file {WORKFLOW}")
        return _lines(WORKFLOW.read_text(encoding="utf-8"))

    def block(self, lines, key, indent, what):
        body = _block(lines, key, indent)
        if body is None:
            self.fail(f"no {what}")
        return body

    def test_triggers_are_pull_request_and_push_to_master(self):
        lines = self.lines()
        on = self.block(lines, "on", 0, "top-level 'on:'")
        self.assertEqual(sorted(_keys(on)), ["pull_request", "push"])
        base = min(_indent(line) for line in on)
        for event in ("pull_request", "push"):
            body = self.block(on, event, base, f"'{event}:' trigger")
            branches = self.block(body, "branches", min(_indent(line) for line in body), f"{event} branches filter")
            flat = " ".join(b.strip() for b in branches)
            self.assertRegex(flat, r"^(?:\[\s*[\"']?master[\"']?\s*\]|-\s*[\"']?master[\"']?)$",
                             f"{event} branches must be exactly [master]")

    def test_no_pull_request_target(self):
        self.assertNotIn("pull_request_target", "\n".join(self.lines()))

    def test_permissions_are_contents_read_only(self):
        lines = self.lines()
        perms = self.block(lines, "permissions", 0, "top-level 'permissions:'")
        flat = " ".join(p.strip() for p in perms)
        self.assertRegex(flat, r"^(?:\{\s*contents:\s*read\s*\}|contents:\s*read)$")
        others = [line for line in lines if re.match(r"^\s+permissions:", line)]
        self.assertEqual(others, [], "no job may set its own permissions")
        self.assertNotIn("secrets.", "\n".join(lines))

    def test_single_tests_job_on_ubuntu_with_timeout(self):
        lines = self.lines()
        jobs = self.block(lines, "jobs", 0, "top-level 'jobs:'")
        self.assertEqual(_keys(jobs), ["tests"])
        job = self.block(jobs, "tests", min(_indent(line) for line in jobs), "'tests' job")
        job_indent = min(_indent(line) for line in job)
        self.assertEqual(_block(job, "runs-on", job_indent), ["ubuntu-latest"])
        timeout = self.block(job, "timeout-minutes", job_indent, "job timeout-minutes")
        self.assertRegex(timeout[0], r"^[1-9]\d*$")

    def test_every_action_is_pinned_to_a_commit_sha(self):
        uses = [m.group(1).strip("\"'") for line in self.lines() for m in [re.search(r"uses:\s*(\S+)", line)] if m]
        self.assertTrue(any(u.startswith("actions/checkout@") for u in uses), "no actions/checkout step")
        self.assertTrue(any(u.startswith("actions/setup-python@") for u in uses), "no actions/setup-python step")
        for use in uses:
            with self.subTest(uses=use):
                self.assertRegex(use, SHA_PINNED)

    def test_checkout_does_not_persist_credentials(self):
        steps = [s for s in _steps(self.lines()) if re.search(r"uses:\s*[\"']?actions/checkout@", s)]
        self.assertEqual(len(steps), 1, "expected one actions/checkout step")
        self.assertRegex(steps[0], r"(?m)^\s+persist-credentials:\s*false\s*$")

    def test_python_is_3_13(self):
        steps = [s for s in _steps(self.lines()) if re.search(r"uses:\s*[\"']?actions/setup-python@", s)]
        self.assertEqual(len(steps), 1, "expected one actions/setup-python step")
        self.assertRegex(steps[0], r"(?m)^\s+python-version:\s*[\"']?3\.13[\"']?\s*$")

    def test_runs_the_readme_test_command(self):
        runs = [m.group(1).strip().strip("\"'") for s in _steps(self.lines())
                for m in [re.search(r"(?m)^\s+run:(.*)$", s)] if m]
        self.assertIn(TEST_COMMAND, runs)


if __name__ == "__main__":
    unittest.main()
