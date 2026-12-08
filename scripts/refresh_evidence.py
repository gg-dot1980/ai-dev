"""Regenerate evidence/validation.json and evidence/manifest.json from actual runs.

Usage: python3 scripts/refresh_evidence.py
Runs unit tests and positive/negative examples in two clean copies of the repository,
then records results and SHA-256 digests of every repository file. Exits nonzero on failure.
Python stdlib only; no network.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXCLUDED_DIRS = {".git", "__pycache__", "out"}
MANIFEST = "evidence/manifest.json"


def tracked_files(root):
    """Repository files covered by the manifest (the manifest cannot contain itself)."""
    files = []
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root)
        if path.is_file() and not EXCLUDED_DIRS.intersection(rel.parts) and not rel.suffix == ".pyc":
            if rel.as_posix() != MANIFEST:
                files.append(rel.as_posix())
    return files


def sha256_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(cmd, cwd, env=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env=env)


def clean_run(index):
    env = dict(os.environ, AI_DEV_EVIDENCE_REFRESH="1")
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "repo"
        shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns(*EXCLUDED_DIRS, "*.pyc"))
        tests = run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"], work, env)
        ran = re.search(r"Ran (\d+) test", tests.stderr)
        skipped = re.search(r"skipped=(\d+)", tests.stderr)
        out = Path(tmp) / "out"
        positive = run([sys.executable, "run_example.py", "--out", str(out)], work)
        negative = run([sys.executable, "run_example.py", "--out", str(Path(tmp) / "neg"), "--negative"], work)
        report = json.loads((out / "result.json").read_text()) if positive.returncode == 0 else None
        candidate = (out / "v2.json").read_bytes() if positive.returncode == 0 else b""
    return {
        "clean_run": index,
        "unit_tests_exit": tests.returncode,
        "unit_tests_ran": int(ran.group(1)) if ran else 0,
        "unit_tests_skipped": int(skipped.group(1)) if skipped else 0,
        "positive_exit": positive.returncode,
        "corrupt_negative_exit": negative.returncode,
        "report": report,
    }, hashlib.sha256(candidate).hexdigest()


def doc_stats(root):
    pages = [p for p in tracked_files(root) if p.endswith(".md")]
    texts = {p: (root / p).read_text(encoding="utf-8") for p in pages}
    bilingual = [p for p, t in texts.items() if 'id="zh-tw"' in t and 'id="english"' in t]
    forms = [p for p in pages if p.startswith("templates/PROJECT-INTAKE.")]
    fields = {p: len(re.findall(r"^\| \d+\. ", texts[p], re.M)) for p in forms}
    return {
        "documentation_pages": len(pages),
        "bilingual_pages": len(bilingual),
        "separate_language_forms": len(forms),
        "intake_fields_per_form": fields,
        "overlay_files": [p for p in ("AGENTS.md", "AGENTS.zh-TW.md") if (root / p).exists()],
    }


def main():
    runs, candidates = zip(*(clean_run(i) for i in (1, 2)))
    ok = all(r["unit_tests_exit"] == 0 and r["positive_exit"] == 0 and r["corrupt_negative_exit"] == 2 for r in runs)
    validation = {
        "scope": "synthetic-local-only",
        "version": (ROOT / "VERSION").read_text().strip(),
        "generated_by": "scripts/refresh_evidence.py",
        "python_version": sys.version.split()[0],
        "clean_runs": list(runs),
        "all_checks_passed": ok,
        "candidate_builds_equal": len(set(candidates)) == 1,
        "candidate_sha256": candidates[0],
        "real_deployment": False,
        "external_ci": "not_configured",
        "independent_review": "not_performed",
        **doc_stats(ROOT),
    }
    (ROOT / "evidence" / "validation.json").write_text(json.dumps(validation, indent=2, ensure_ascii=False) + "\n")
    manifest = {p: sha256_file(ROOT / p) for p in tracked_files(ROOT)}
    (ROOT / MANIFEST).write_text(json.dumps(manifest, indent=2) + "\n")
    check = run([sys.executable, "-m", "unittest", "tests.test_hardening.EvidenceTests"], ROOT)
    print(json.dumps({"all_checks_passed": ok, "manifest_files": len(manifest), "manifest_check_exit": check.returncode}))
    return 0 if ok and check.returncode == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
