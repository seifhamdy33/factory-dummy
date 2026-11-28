import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(*args, stdin=None):
    return subprocess.run(
        [sys.executable, "-m", "textkit", *args],
        input=stdin, capture_output=True, cwd=ROOT, timeout=30,
    )


class Cli(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = tmp.name

    def write(self, name, data):
        path = os.path.join(self.dir, name)
        with open(path, "wb") as f:
            f.write(data)
        return path

    def test_utf8_file(self):
        path = self.write("u.txt", "élan über ñu\n".encode("utf-8"))
        result = run("title", path)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.decode("utf-8").splitlines(), ["Élan Über Ñu"])

    def test_utf8_stdin(self):
        result = run("reverse", stdin="élan über\n".encode("utf-8"))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.decode("utf-8").splitlines(), ["über élan"])

    def test_crlf_lines(self):
        path = self.write("crlf.txt", b"a b\r\n\r\nc d\r\n")
        result = run("reverse", path)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.decode("utf-8").splitlines(), ["b a", "", "d c"])

    def test_last_line_without_newline(self):
        path = self.write("nonl.txt", b"one two")
        result = run("title", path)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.decode("utf-8").splitlines(), ["One Two"])

    def test_invalid_utf8(self):
        path = self.write("bad.txt", b"\xff\xfe bad\n")
        result = run("count", path)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, b"")
        stderr = result.stderr.decode("utf-8", "replace")
        self.assertTrue(stderr.startswith(f"textkit: error: {path}: "), stderr)
        self.assertNotIn("Traceback", stderr)

    def test_directory(self):
        result = run("count", self.dir)
        self.assertEqual(result.returncode, 1)
        stderr = result.stderr.decode("utf-8", "replace")
        self.assertTrue(stderr.startswith(f"textkit: error: {self.dir}: "), stderr)
        self.assertNotIn("Traceback", stderr)

    def test_unknown_subcommand(self):
        result = run("shout")
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"usage:", result.stderr)


if __name__ == "__main__":
    unittest.main()
