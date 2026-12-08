"""Generate evidence from explicit release files, with fail-closed gates."""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = 'evidence/manifest.json'
VALIDATION = 'evidence/validation.json'
ALLOWLIST = 'scripts/release_files.json'


def safe_file(root, name):
    if not isinstance(name, str) or not name or '\\' in name:
        raise ValueError('invalid release path')
    rel = PurePosixPath(name)
    if rel.is_absolute() or rel.as_posix() != name or any(p in ('.', '..') for p in rel.parts):
        raise ValueError('noncanonical release path')
    for part in rel.parts:
        lower = part.lower()
        if lower in ('.git', '__pycache__', '.env', '.ssh', '.venv') or lower.startswith('.env.') or lower.endswith(('.pem', '.key', '.pyc')):
            raise ValueError('forbidden release path')
    path = root
    for part in rel.parts:
        path = path / part
        if path.is_symlink():
            raise ValueError('symlinks are not release files')
    if not path.is_file():
        raise ValueError('missing release file: ' + name)
    return path


def tracked_files(root):
    """Explicit reviewed publication allowlist, not a worktree scan or Git index."""
    values = json.loads(safe_file(root, ALLOWLIST).read_text(encoding='utf-8'))
    if not isinstance(values, list) or not all(isinstance(p, str) for p in values):
        raise ValueError('allowlist must be a list of strings')
    if len(set(values)) != len(values) or MANIFEST in values or not {ALLOWLIST, VALIDATION}.issubset(values):
        raise ValueError('invalid release allowlist')
    for name in values:
        safe_file(root, name)
    return sorted(values)


def check_git_inventory(root, names):
    """On a Git checkout, require the staged index to match the approved list."""
    if not (root / ".git").exists():
        return
    result = subprocess.run(["git", "ls-files", "--cached", "-z"], cwd=root, capture_output=True, check=True)
    indexed = set(result.stdout.decode("utf-8").rstrip("\0").split("\0"))
    if indexed != set(names) | {MANIFEST}:
        raise ValueError("Git index differs from release allowlist; review and stage approved paths first")


def git_source(root, names):
    """Informational provenance: HEAD commit and whether approved non-evidence files match it."""
    if not (root / '.git').exists():
        return {'source_commit': None, 'source_matches_commit': None}
    head = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=root, capture_output=True, text=True)
    if head.returncode:
        return {'source_commit': None, 'source_matches_commit': None}
    sources = [n for n in names if n != VALIDATION]
    diff = subprocess.run(['git', 'diff', '--quiet', 'HEAD', '--', *sources], cwd=root)
    return {'source_commit': head.stdout.strip(), 'source_matches_commit': diff.returncode == 0}


def sha256_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def manifest_for(root):
    return {p: sha256_file(safe_file(root, p)) for p in tracked_files(root)}


def source_digest(manifest):
    sources = {p: h for p, h in manifest.items() if p != VALIDATION}
    return hashlib.sha256(json.dumps(sources, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def copy_release(root, dest):
    for name in tracked_files(root):
        target = dest / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(safe_file(root, name), target)


def run(cmd, cwd):
    env = dict(os.environ)
    env.pop('AI_DEV_EVIDENCE_REFRESH', None)
    result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env=env)
    if result.returncode and result.stderr:
        print(result.stderr[-4000:], file=sys.stderr)
    return result


def unit_tests(root, *flags):
    proc = run([sys.executable, '-m', 'scripts.run_tests', *flags], root)
    counts = json.loads(proc.stdout)
    return {'exit': proc.returncode, **counts}


def tests_passed(counts, expected_skips=0):
    keys = ('exit', 'ran', 'passed', 'skipped', 'failures', 'errors', 'expected_failures', 'unexpected_successes')
    if not isinstance(counts, dict) or any(type(counts.get(k)) is not int or counts[k] < 0 for k in keys):
        return False
    return (counts['exit'] == 0 and counts['ran'] > 0 and counts['skipped'] == expected_skips
            and counts['passed'] + expected_skips == counts['ran']
            and not any(counts[k] for k in keys[4:]))


def clean_run(root, out, index):
    tests = unit_tests(root, '--skip-manifest')
    positive = run([sys.executable, 'run_example.py', '--out', str(out / 'positive')], root)
    negative = run([sys.executable, 'run_example.py', '--out', str(out / 'negative'), '--negative'], root)
    report = None
    candidate = None
    if positive.returncode == 0:
        report = json.loads((out / 'positive' / 'result.json').read_text())
        candidate = sha256_file(out / 'positive' / 'v2.json')
    return {'clean_run': index, 'unit_tests': tests, 'positive_exit': positive.returncode,
            'corrupt_negative_exit': negative.returncode, 'report': report, 'candidate_sha256': candidate}, candidate


def clean_gate(runs, candidates):
    if (not isinstance(runs, (list, tuple)) or not isinstance(candidates, (list, tuple))
            or len(runs) != 2 or len(candidates) != 2
            or any(not isinstance(c, str) or not re.fullmatch(r'[0-9a-f]{64}', c) for c in candidates)
            or candidates[0] != candidates[1]):
        return False
    return all(isinstance(r, dict) and tests_passed(r.get('unit_tests'), 1)
               and r.get('positive_exit') == 0 and r.get('corrupt_negative_exit') == 2
               and r.get('candidate_sha256') == c and isinstance(r.get('report'), dict)
               and r['report'].get('candidate_sha256') == c and r['report'].get('rollback_equal') is True
               for r, c in zip(runs, candidates))


def verify_saved_evidence(root):
    try:
        manifest = manifest_for(root)
        if json.loads(safe_file(root, MANIFEST).read_text(encoding='utf-8')) != manifest:
            return False
        validation = json.loads(safe_file(root, VALIDATION).read_text(encoding='utf-8'))
        if not isinstance(validation, dict):
            return False
        runs = validation.get('clean_runs')
        if not isinstance(runs, list) or not all(isinstance(r, dict) for r in runs):
            return False
        candidates = [r.get('candidate_sha256') for r in runs]
        return (validation.get('all_checks_passed') is True
                and validation.get('candidate_builds_equal') is True
                and validation.get('source_files_sha256') == source_digest(manifest)
                and validation.get('version') == (root / 'VERSION').read_text().strip()
                and clean_gate(runs, candidates)
                and validation.get('candidate_sha256') == candidates[0]
                and tests_passed(validation.get('post_manifest_full_suite')))
    except (ValueError, OSError, TypeError):
        return False


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true', help='verify sealed evidence, without rerunning tests')
    args = parser.parse_args()
    check_git_inventory(ROOT, tracked_files(ROOT))
    if args.check:
        ok = verify_saved_evidence(ROOT)
        print(json.dumps({'all_checks_passed': ok, 'mode': 'saved-evidence-check'}))
        return 0 if ok else 1
    initial = manifest_for(ROOT)
    with tempfile.TemporaryDirectory() as tmp:
        temp = Path(tmp)
        runs, candidates = [], []
        for i in (1, 2):
            work = temp / f'repo{i}'
            copy_release(ROOT, work)
            if manifest_for(work) != initial:
                raise ValueError('release snapshot differs from source')
            result, candidate = clean_run(work, temp / f'out{i}', i)
            if manifest_for(work) != initial:
                raise ValueError('test mutated release snapshot')
            runs.append(result)
            candidates.append(candidate)
        equal = candidates[0] is not None and candidates[0] == candidates[1]
        ok = clean_gate(runs, candidates)
        if not ok:
            print(json.dumps({'all_checks_passed': False, 'candidate_builds_equal': equal, 'clean_runs': runs}))
            return 1
        stage = temp / 'repo1'
        validation = {'scope': 'synthetic-local-only', 'version': (stage / 'VERSION').read_text().strip(),
                      'generated_by': 'scripts/refresh_evidence.py', 'python_version': sys.version.split()[0],
                      'clean_runs': runs, 'candidate_builds_equal': equal, 'candidate_sha256': candidates[0],
                      'source_files_sha256': source_digest(initial), **git_source(ROOT, tracked_files(ROOT)),
                      'all_checks_passed': False, 'real_deployment': False, 'external_ci': 'not_configured',
                      'independent_review': 'not_performed'}
        # First seal, then run the entire suite (including manifest) with no skips.
        write_json(stage / VALIDATION, validation)
        write_json(stage / MANIFEST, manifest_for(stage))
        full = unit_tests(stage)
        validation['post_manifest_full_suite'] = full
        if not tests_passed(full):
            print(json.dumps({'all_checks_passed': False, 'post_manifest_full_suite': full}))
            return 1
        # Recording the full-suite result changes validation bytes. Seal again and
        # verify this final seal before replacing the root evidence. The final check
        # is printed, not embedded in the file it verifies (no self-reference).
        validation['all_checks_passed'] = True
        write_json(stage / VALIDATION, validation)
        write_json(stage / MANIFEST, manifest_for(stage))
        sealed = unit_tests(stage, '--manifest-only')
        if not tests_passed(sealed) or not verify_saved_evidence(stage) or manifest_for(ROOT) != initial:
            print(json.dumps({'all_checks_passed': False, 'final_seal_check': sealed}))
            return 1
        check_git_inventory(ROOT, tracked_files(ROOT))
        safe_file(ROOT, VALIDATION)
        if (ROOT / MANIFEST).is_symlink():
            raise ValueError('manifest cannot be a symlink')
        for name in (VALIDATION, MANIFEST):
            dest = ROOT / name
            with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as f:
                f.write((stage / name).read_bytes())
                pending = Path(f.name)
            os.replace(pending, dest)
        final = unit_tests(ROOT, '--manifest-only')
        ok = tests_passed(final) and verify_saved_evidence(ROOT)
        if not ok:
            validation['all_checks_passed'] = False
            validation['failure'] = 'final root seal check failed; evidence must be regenerated'
            write_json(ROOT / VALIDATION, validation)
        print(json.dumps({'all_checks_passed': ok, 'manifest_files': len(manifest_for(ROOT)),
                          'final_seal_check': final}))
        return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
