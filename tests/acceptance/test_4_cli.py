"""Acceptance checks for issue #4: `python -m textkit count|title|reverse [FILE]`."""
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEXT = "hello big world\n\nfoo bar\n"
EXPECTED = {
    "count": "5\n",
    "title": "Hello Big World\n\nFoo Bar\n",
    "reverse": "world big hello\n\nbar foo\n",
}


def run(*args, stdin=None):
    return subprocess.run(
        [sys.executable, "-m", "textkit", *args],
        input=stdin, capture_output=True, text=True, encoding="utf-8", cwd=ROOT, timeout=30,
    )


class CliAcceptance(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = tmp.name

    def write(self, name, text):
        path = os.path.join(self.dir, name)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        return path

    def assertOk(self, result, stdout):
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, stdout)

    def test_1_file(self):
        path = self.write("in.txt", TEXT)
        for cmd, expected in EXPECTED.items():
            with self.subTest(cmd=cmd):
                self.assertOk(run(cmd, path), expected)

    def test_2_stdin(self):
        for cmd, expected in EXPECTED.items():
            for args in ((cmd, "-"), (cmd,)):
                with self.subTest(args=args):
                    self.assertOk(run(*args, stdin=TEXT), expected)

    def test_3_empty_file(self):
        path = self.write("empty.txt", "")
        for cmd, expected in {"count": "0\n", "title": "", "reverse": ""}.items():
            with self.subTest(cmd=cmd):
                self.assertOk(run(cmd, path), expected)

    def test_4_missing_file(self):
        path = os.path.join(self.dir, "does-not-exist.txt")
        for cmd in EXPECTED:
            with self.subTest(cmd=cmd):
                result = run(cmd, path)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertEqual(result.stdout, "")
                self.assertTrue(result.stderr.startswith("textkit: error:"), result.stderr)
                self.assertNotIn("Traceback", result.stderr)

    def test_5_no_subcommand(self):
        result = run()
        self.assertEqual(result.returncode, 2, result.stderr)

    def test_6_readme_end_to_end(self):
        from textkit import count_words

        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
            expected = count_words(f.read())
        self.assertOk(run("count", "README.md"), f"{expected}\n")


if __name__ == "__main__":
    unittest.main()
