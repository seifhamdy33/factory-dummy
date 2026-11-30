"""Acceptance check for issue #133: tests/test_chars_api.py pins the public functions defined in textkit.chars by name.

The pin runs in a copy of the repo, against chars.py as it is and against changed versions of it: it must pass on the
first and fail on every version whose set of public function names differs. Names that are private, imported or not
functions are no part of that set. The names are read from chars.py, so this check holds for any later set of them.
"""
import ast
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHARS = (ROOT / "textkit" / "chars.py").read_text(encoding="utf-8")
PUBLIC = [node for node in ast.parse(CHARS).body
          if isinstance(node, ast.FunctionDef) and not node.name.startswith("_")]


def run_pin(chars):
    """Run tests/test_chars_api.py in a copy of the repo where textkit/chars.py is `chars`."""
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copytree(ROOT / "textkit", Path(tmp) / "textkit", ignore=shutil.ignore_patterns("__pycache__"))
        (Path(tmp) / "tests").mkdir()
        for name in ("__init__.py", "test_chars_api.py"):
            shutil.copy(ROOT / "tests" / name, Path(tmp) / "tests" / name)
        (Path(tmp) / "textkit" / "chars.py").write_text(chars, encoding="utf-8")
        env = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
        return subprocess.run([sys.executable, "-B", "-m", "unittest", "-q", "tests.test_chars_api"], cwd=tmp, env=env,
                              capture_output=True, text=True)


def renamed(node):
    return re.sub(rf"\bdef {node.name}\b", f"def {node.name}_renamed", CHARS)


def removed(node):
    lines = CHARS.splitlines(keepends=True)
    return "".join(lines[:node.lineno - 1] + lines[node.end_lineno:])


class CharsApiAcceptance(unittest.TestCase):
    def test_done_when(self):
        self.assertTrue((ROOT / "tests" / "test_chars_api.py").is_file(), "tests/test_chars_api.py does not exist")
        self.assertTrue(PUBLIC, "textkit/chars.py defines no public function")

        same_names = {"as it is": CHARS}
        for label, code in {"a private function": "def _helper():\n    return 0\n",
                            "an imported function": "from textwrap import dedent\n",
                            "a class": "class Extra:\n    pass\n",
                            "a constant": "EXTRA = 1\n"}.items():
            same_names[f"plus {label}"] = f"{CHARS}\n\n{code}"
        for label, chars in same_names.items():
            with self.subTest(chars=label):
                result = run_pin(chars)
                self.assertEqual(result.returncode, 0, result.stderr)
                # At least one test ran, and none was skipped.
                self.assertRegex(result.stderr, r"(?m)^Ran [1-9]\d* tests? in ")
                self.assertRegex(result.stderr, r"(?m)^OK$")

        other_names = {"plus a public function": f"{CHARS}\n\ndef extra():\n    return 0\n"}
        for node in PUBLIC:
            other_names[f"{node.name} renamed"] = renamed(node)
            other_names[f"{node.name} removed"] = removed(node)
        for label, chars in other_names.items():
            with self.subTest(chars=label):
                result = run_pin(chars)
                self.assertEqual(result.returncode, 1, f"the pin passed with chars.py changed: {result.stderr}")


if __name__ == "__main__":
    unittest.main()
