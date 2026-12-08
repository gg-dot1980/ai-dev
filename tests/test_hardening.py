"""Regression tests for v0.1.3 hardening: input validation, example exit codes, evidence and overlay parity."""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from core.artifact import build, digest, verify

ROOT = Path(__file__).resolve().parent.parent


class VerifyInputTests(unittest.TestCase):
    def test_non_object_json_rejected_as_value_error(self):
        for data in (b"[1]\n", b"1\n", b'"v1"\n', b"null\n"):
            with self.subTest(data=data), self.assertRaises(ValueError):
                verify(data, digest(data))

    def test_invalid_json_rejected(self):
        data = b"{not json\n"
        with self.assertRaises(ValueError):
            verify(data, digest(data))

    def test_malformed_expected_digest_rejected(self):
        data = build("v1")
        for bad in (None, 123, "", digest(data)[:63], digest(data).upper() + "0"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                verify(data, bad)


class ExampleExitCodeTests(unittest.TestCase):
    def run_example(self, *extra, optimize=False):
        with tempfile.TemporaryDirectory() as out:
            cmd = [sys.executable] + (["-O"] if optimize else []) + ["run_example.py", "--out", out, *extra]
            return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True).returncode

    def test_positive_exits_zero(self):
        self.assertEqual(self.run_example(), 0)

    def test_negative_exits_two(self):
        self.assertEqual(self.run_example("--negative"), 2)

    def test_exit_codes_hold_under_optimize(self):
        self.assertEqual(self.run_example(optimize=True), 0)
        self.assertEqual(self.run_example("--negative", optimize=True), 2)


class EvidenceTests(unittest.TestCase):
    @unittest.skipIf(os.environ.get("AI_DEV_EVIDENCE_REFRESH") == "1", "evidence is being regenerated")
    def test_manifest_matches_repository_files(self):
        sys.path.insert(0, str(ROOT))
        from scripts.refresh_evidence import tracked_files, sha256_file
        manifest = json.loads((ROOT / "evidence" / "manifest.json").read_text())
        expected = {p: sha256_file(ROOT / p) for p in tracked_files(ROOT)}
        self.assertEqual(sorted(manifest), sorted(expected), "manifest file list is stale; run scripts/refresh_evidence.py")
        stale = [p for p in expected if manifest[p] != expected[p]]
        self.assertEqual(stale, [], "manifest digests are stale; run scripts/refresh_evidence.py")


class OverlayParityTests(unittest.TestCase):
    @staticmethod
    def outline(path):
        lines = (ROOT / path).read_text(encoding="utf-8").splitlines()
        sections, current = [], None
        for line in lines:
            if line.startswith("## "):
                current = [0]
                sections.append(current)
            elif current is not None and re.match(r"^(- |\d+\. )", line):
                current[0] += 1
        return [s[0] for s in sections]

    def test_english_and_chinese_overlay_outlines_match(self):
        self.assertEqual(self.outline("AGENTS.md"), self.outline("AGENTS.zh-TW.md"))


if __name__ == "__main__":
    unittest.main()
