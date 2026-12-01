"""Acceptance check for issue #187: requirements-runtime.txt at the repo root records that textkit has no runtime
dependencies.

The file is read as bytes, so a BOM, a CRLF line ending, a second line or a missing final newline fails the check.
"""
import unittest
from pathlib import Path

MANIFEST = Path(__file__).resolve().parents[2] / "requirements-runtime.txt"


class RuntimeRequirementsAcceptance(unittest.TestCase):
    def test_done_when(self):
        self.assertTrue(MANIFEST.is_file(), "requirements-runtime.txt is not at the repo root")
        self.assertEqual(MANIFEST.read_bytes(), b"# textkit has no runtime dependencies\n")


if __name__ == "__main__":
    unittest.main()
