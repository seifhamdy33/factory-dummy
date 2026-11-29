"""Acceptance check for issue #60: LICENSE at the repo root holds the full Apache-2.0 text the owner chose.

The owner chose Apache-2.0 with the copyright line "Copyright 2026 textkit authors". Expected file: the canonical
text from https://www.apache.org/licenses/LICENSE-2.0.txt (SHA-256 cfc7749b96f63bd31c3c42b5c471bf756814053e847c
10f3eb003417bc523d30), with the appendix's "Copyright [yyyy] [name of copyright owner]" filled in as that line.
Whitespace and line endings are not compared: the hash is over the text's words joined by single spaces.
"""
import hashlib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COPYRIGHT = "Copyright 2026 textkit authors"
EXPECTED_SHA256 = "ccb95da3a78418ae9ecb116501a88e28d3abd917137472f198081d56a9e04b89"


class LicenseAcceptance(unittest.TestCase):
    def test_done_when(self):
        path = ROOT / "LICENSE"
        self.assertTrue(path.is_file(), "no LICENSE file at the repo root")
        text = path.read_text(encoding="utf-8")
        self.assertIn("Apache License", text)
        self.assertIn("Version 2.0, January 2004", text)
        self.assertIn("END OF TERMS AND CONDITIONS", text)
        self.assertIn(COPYRIGHT, text)
        self.assertFalse("[yyyy]" in text, "the appendix copyright placeholder is not filled in")
        digest = hashlib.sha256(" ".join(text.split()).encode("utf-8")).hexdigest()
        self.assertEqual(digest, EXPECTED_SHA256, "LICENSE differs from the canonical Apache-2.0 text")


if __name__ == "__main__":
    unittest.main()
