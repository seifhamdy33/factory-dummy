import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest
import unittest.mock

from textkit.cli import main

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

    def test_utf8_bom_file(self):
        path = self.write("bom.txt", b"\xef\xbb\xbfhello world\n")
        result = run("title", path)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.decode("utf-8").splitlines(), ["Hello World"])

    def test_utf8_bom_stdin(self):
        result = run("reverse", stdin=b"\xef\xbb\xbfhello world\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.decode("utf-8").splitlines(), ["world hello"])

    def test_invalid_utf8_stdin(self):
        result = run("count", stdin=b"\xff\xfe\n")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, b"")
        stderr = result.stderr.decode("utf-8", "replace")
        self.assertTrue(stderr.startswith("textkit: error: -: "), stderr)
        self.assertNotIn("Traceback", stderr)

    def test_stdout_closed_early(self):
        path = self.write("big.txt", b"a b c\n" * 200000)
        proc = subprocess.Popen([sys.executable, "-m", "textkit", "reverse", path], cwd=ROOT,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        out, err = proc.stdout, proc.stderr
        assert out is not None and err is not None
        self.assertEqual(out.readline().strip(), b"c b a")
        out.close()
        stderr = err.read().decode("utf-8", "replace")
        err.close()
        proc.wait(timeout=30)
        self.assertEqual(stderr, "")

    def test_no_stdin(self):
        err = io.StringIO()
        with contextlib.redirect_stderr(err), unittest.mock.patch("sys.stdin", None):
            self.assertEqual(main(["count"]), 1)
        self.assertTrue(err.getvalue().startswith("textkit: error: -: "), err.getvalue())

    def test_unknown_subcommand(self):
        result = run("shout")
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"usage:", result.stderr)


if __name__ == "__main__":
    unittest.main()
