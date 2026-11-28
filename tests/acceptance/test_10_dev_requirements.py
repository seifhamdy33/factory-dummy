"""Acceptance checks for issue #10: requirements-dev.txt lists pyflakes, and the README says how to install it."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def readme_test_section(readme):
    """Return the README section (split on Markdown headings outside code fences) that holds the test command."""
    sections, current, in_fence = [], [], False
    for line in readme.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
        if not in_fence and re.match(r"#{1,6}\s", line) and current:
            sections.append("\n".join(current))
            current = []
        current.append(line)
    sections.append("\n".join(current))
    matches = [s for s in sections if "python -m unittest" in s]
    return matches[0] if matches else ""


class DevRequirementsAcceptance(unittest.TestCase):
    def test_requirements_dev_lists_only_pyflakes(self):
        path = ROOT / "requirements-dev.txt"
        self.assertTrue(path.is_file(), "requirements-dev.txt is missing at the repo root")
        lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
        self.assertEqual(lines, ["pyflakes"])

    def test_readme_test_section_says_how_to_install_the_linter(self):
        section = readme_test_section((ROOT / "README.md").read_text(encoding="utf-8"))
        self.assertTrue(section, "README has no section with the test command")
        self.assertIn("pip install -r requirements-dev.txt", section)
        self.assertRegex(section, r"(?i)\blinter\b", "the test section doesn't say the command installs the linter")


if __name__ == "__main__":
    unittest.main()
