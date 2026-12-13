import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from src.cli import main


class TestCli(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.path = self.root / "input.json"
        self.data = dict(company_name="Alias A1", document_title="Invoice",
                         date="2026-01-01", content="PRIVATE_TEST_MARKER")

    def invoke(self, data):
        self.path.write_text(json.dumps(data), encoding="utf-8")
        before = self.path.read_bytes()
        stdout, stderr = io.StringIO(), io.StringIO()
        cwd = Path.cwd()
        try:
            os.chdir(self.root)
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                status = main([str(self.path)])
        finally:
            os.chdir(cwd)
        self.assertEqual(self.path.read_bytes(), before)
        self.assertEqual(sorted(p.name for p in self.root.iterdir()), ["input.json"])
        self.assertNotIn("PRIVATE_TEST_MARKER", stdout.getvalue() + stderr.getvalue())
        return status, stdout.getvalue(), stderr.getvalue()

    def test_known_company_read_only(self):
        status, out, err = self.invoke(self.data)
        self.assertEqual(status, 0)
        self.assertEqual(err, "")
        self.assertEqual(json.loads(out), {
            "company": "Company A",
            "suggested_filename": "Company_A_Invoice_2026-01-01.json",
            "company_matched": True,
            "requires_review": True,
        })

    def test_unknown_company_requires_review(self):
        status, out, _ = self.invoke(dict(self.data, company_name="Example Corp"))
        self.assertEqual(status, 0)
        self.assertFalse(json.loads(out)["company_matched"])
        self.assertTrue(json.loads(out)["requires_review"])

    def test_invalid_metadata_fails_without_writes(self):
        status, out, err = self.invoke(dict(self.data, date=""))
        self.assertEqual(status, 1)
        self.assertEqual(out, "")
        self.assertIn("error", json.loads(err))

    def test_module_entrypoint(self):
        self.path.write_text(json.dumps(self.data), encoding="utf-8")
        repo = Path(__file__).resolve().parents[1]
        run = subprocess.run(
            [sys.executable, "-B", "-m", "src.cli", str(self.path)],
            cwd=repo, capture_output=True, text=True, check=True,
        )
        self.assertTrue(json.loads(run.stdout)["requires_review"])
        self.assertEqual(run.stderr, "")


if __name__ == "__main__":
    unittest.main()
