"""Hardening, evidence gates and translation structure regression tests."""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from core.artifact import build, digest, verify
from scripts import refresh_evidence as evidence

ROOT = Path(__file__).resolve().parent.parent


class VerifyInputTests(unittest.TestCase):
    def test_non_object_json_rejected_as_value_error(self):
        for data in (b'[1]\n', b'1\n', b'"v1"\n', b'null\n'):
            with self.subTest(data=data), self.assertRaises(ValueError):
                verify(data, digest(data))

    def test_invalid_json_rejected(self):
        data = b'{not json\n'
        with self.assertRaises(ValueError):
            verify(data, digest(data))

    def test_malformed_expected_digest_rejected(self):
        data = build('v1')
        for bad in (None, 123, '', digest(data)[:63], digest(data).upper() + '0'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                verify(data, bad)


class ExampleExitCodeTests(unittest.TestCase):
    def run_example(self, *extra, optimize=False):
        with tempfile.TemporaryDirectory() as out:
            cmd = [sys.executable] + (['-O'] if optimize else []) + ['run_example.py', '--out', out, *extra]
            return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True).returncode

    def test_positive_exits_zero(self):
        self.assertEqual(self.run_example(), 0)

    def test_negative_exits_two(self):
        self.assertEqual(self.run_example('--negative'), 2)

    def test_exit_codes_hold_under_optimize(self):
        self.assertEqual(self.run_example(optimize=True), 0)
        self.assertEqual(self.run_example('--negative', optimize=True), 2)


class EvidenceTests(unittest.TestCase):
    @unittest.skipIf(os.environ.get('AI_DEV_EVIDENCE_REFRESH') == '1', 'evidence is being regenerated')
    def test_manifest_matches_repository_files(self):
        manifest = json.loads(evidence.safe_file(ROOT, evidence.MANIFEST).read_text(encoding='utf-8'))
        self.assertEqual(manifest, evidence.manifest_for(ROOT), 'release manifest stale; regenerate evidence')


class ReleaseAllowlistTests(unittest.TestCase):
    def fixture(self, root, extra=()):
        names = [evidence.ALLOWLIST, evidence.VALIDATION, 'VERSION', *extra]
        for name in (evidence.ALLOWLIST, evidence.VALIDATION, 'VERSION'):
            p = root / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text('{}' if name != 'VERSION' else '0.1.4\n')
        (root / evidence.ALLOWLIST).write_text(json.dumps(names))
        return sorted(names)

    def test_unlisted_files_are_not_manifested_or_copied(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, dest = Path(tmp) / 'src', Path(tmp) / 'copy'
            names = self.fixture(root)
            (root / '.env').write_text('SYNTHETIC SECRET')
            (root / 'temporary.txt').write_text('unapproved')
            self.assertEqual(sorted(evidence.manifest_for(root)), names)
            evidence.copy_release(root, dest)
            self.assertFalse((dest / '.env').exists())
            self.assertFalse((dest / 'temporary.txt').exists())

    def test_forbidden_and_noncanonical_paths_rejected(self):
        for name in ('../outside', '/absolute', 'a/../b', './VERSION', 'x//y', '.env', '.env.local', 'key.pem', 'x\\y', evidence.MANIFEST):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                self.fixture(root, [name])
                with self.assertRaises(ValueError):
                    evidence.tracked_files(root)

    def test_missing_duplicate_and_symlink_rejected(self):
        for name in ('missing.txt', 'VERSION', 'link.txt'):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                self.fixture(root, [name])
                (root / 'link.txt').symlink_to(root / 'VERSION')
                with self.assertRaises(ValueError):
                    evidence.tracked_files(root)

    def test_git_index_must_match_allowlist(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            names = self.fixture(root)
            (root / '.git').mkdir()
            approved = '\0'.join([*names, evidence.MANIFEST]) + '\0'
            with patch.object(evidence.subprocess, 'run', return_value=subprocess.CompletedProcess([], 0, approved.encode())):
                evidence.check_git_inventory(root, names)
            with patch.object(evidence.subprocess, 'run', return_value=subprocess.CompletedProcess([], 0, (approved + 'unapproved.txt\0').encode())):
                with self.assertRaises(ValueError):
                    evidence.check_git_inventory(root, names)

    def test_manifest_changes_when_approved_file_changes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            before = evidence.manifest_for(root)
            (root / 'VERSION').write_text('changed')
            self.assertNotEqual(before, evidence.manifest_for(root))
            self.assertNotEqual(evidence.source_digest(before), evidence.source_digest(evidence.manifest_for(root)))


class GateTests(unittest.TestCase):
    @staticmethod
    def counts(skipped=1, **changes):
        return dict(exit=0, ran=4, passed=4-skipped, skipped=skipped, failures=0, errors=0,
                    expected_failures=0, unexpected_successes=0) | changes

    def clean_result(self, candidate):
        return {'unit_tests': self.counts(), 'positive_exit': 0, 'corrupt_negative_exit': 2,
                'report': {'candidate_sha256': candidate, 'rollback_equal': True}, 'candidate_sha256': candidate}

    def test_equal_candidates_required(self):
        a, b = 'a' * 64, 'b' * 64
        self.assertTrue(evidence.clean_gate([self.clean_result(a), self.clean_result(a)], [a, a]))
        self.assertFalse(evidence.clean_gate([self.clean_result(a), self.clean_result(b)], [a, b]))
        self.assertFalse(evidence.clean_gate([self.clean_result(a), self.clean_result(a)], [None, None]))

    def test_bad_test_counts_and_unexpected_skips_fail(self):
        self.assertTrue(evidence.tests_passed(self.counts(0)))
        self.assertTrue(evidence.tests_passed(self.counts(1), 1))
        self.assertFalse(evidence.tests_passed(self.counts(1)))
        self.assertFalse(evidence.tests_passed(self.counts(0, failures=1)))
        self.assertFalse(evidence.tests_passed(self.counts(0, expected_failures=1)))
        self.assertFalse(evidence.tests_passed(self.counts(0, ran=0, passed=0)))

    def test_refresh_rejects_unequal_builds_without_replacing_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ReleaseAllowlistTests().fixture(root)
            old = (root / evidence.VALIDATION).read_bytes()
            a, b = 'a' * 64, 'b' * 64
            with patch.object(evidence, 'ROOT', root), patch.object(sys, 'argv', ['refresh_evidence']), \
                    patch.object(evidence, 'clean_run', side_effect=[(self.clean_result(a), a), (self.clean_result(b), b)]), \
                    patch('builtins.print'):
                self.assertEqual(evidence.main(), 1)
            self.assertEqual((root / evidence.VALIDATION).read_bytes(), old)
            self.assertFalse((root / evidence.MANIFEST).exists())

    def test_pending_or_stale_evidence_is_not_accepted(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ReleaseAllowlistTests().fixture(root)
            evidence.write_json(root / evidence.MANIFEST, evidence.manifest_for(root))
            self.assertFalse(evidence.verify_saved_evidence(root))
            (root / evidence.VALIDATION).write_text('null')
            self.assertFalse(evidence.verify_saved_evidence(root))

    def test_bad_report_and_wrong_negative_exit_fail(self):
        a = 'a' * 64
        good = self.clean_result(a)
        for bad in (dict(good, corrupt_negative_exit=0), dict(good, report=None),
                    dict(good, report={'candidate_sha256': a, 'rollback_equal': False})):
            self.assertFalse(evidence.clean_gate([good, bad], [a, a]))


class OverlayParityTests(unittest.TestCase):
    @staticmethod
    def rule_ids(path):
        return re.findall(r'\[(?:CL|CD|PF|A|W|C|D|T|R)\d{2}(?:\.\d{2})?\]', path.read_text(encoding='utf-8'))

    def test_translation_rule_ids_match_in_order(self):
        for en, zh in (('AGENTS.md', 'AGENTS.zh-TW.md'),
                       ('profiles/chatgpt-work/AGENTS.md', 'profiles/chatgpt-work/AGENTS.zh-TW.md'),
                       ('profiles/chatgpt-work/WORKFLOW.en.md', 'profiles/chatgpt-work/WORKFLOW.zh-TW.md'),
                       ('profiles/claude-code/CLAUDE.md', 'profiles/claude-code/CLAUDE.zh-TW.md'),
                       ('profiles/claude-code/WORKFLOW.en.md', 'profiles/claude-code/WORKFLOW.zh-TW.md'),
                       ('docs/CORE.en.md', 'docs/CORE.zh-TW.md'),
                       ('docs/TESTING.en.md', 'docs/TESTING.zh-TW.md'),
                       ('docs/RELEASE.en.md', 'docs/RELEASE.zh-TW.md'),
                       ('research/AUTHORIZATION.en.md', 'research/AUTHORIZATION.zh-TW.md')):
            with self.subTest(en=en):
                left, right = self.rule_ids(ROOT / en), self.rule_ids(ROOT / zh)
                self.assertTrue(left, 'missing rule IDs')
                self.assertEqual(len(set(left)), len(left), 'duplicate rule ID')
                self.assertEqual(left, right, 'structure mismatch; semantic review is separate')

    def test_english_entry_is_compact_and_english_only(self):
        entry = (ROOT / 'AGENTS.md').read_text(encoding='utf-8')
        self.assertLessEqual(len(entry.encode()), 3500)
        self.assertIsNone(re.search(r'[\u3400-\u9fff]', entry))



class ProfileRegistryTests(unittest.TestCase):
    def test_profiles_and_core(self):
        registry = json.loads((ROOT / 'profiles/REGISTRY.json').read_text())
        ids = [p['id'] for p in registry['profiles']]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue({'chatgpt-work', 'claude-code'}.issubset(ids))
        core = json.loads((ROOT / 'docs/CORE-SOURCE.json').read_text(encoding='utf-8'))
        self.assertEqual(registry['core_version'], core['canonical_core_version'])
        for item in registry['profiles']:
            path = evidence.safe_file(ROOT, item['manifest'])
            profile = json.loads(path.read_text())
            self.assertEqual(profile['id'], item['id'])
            self.assertEqual(profile['core_version'], registry['core_version'])
            self.assertEqual(profile['version'], (path.parent / 'VERSION').read_text().strip())
            self.assertEqual(profile['default_language'], 'en')
            for name in [profile['entry'], profile['human_reference'], *profile['guides']]:
                evidence.safe_file(path.parent, name)
            entry = (path.parent / profile['entry']).read_text()
            self.assertLessEqual(len(entry.encode()), 3500)
            self.assertIsNone(re.search(r'[\u3400-\u9fff]', entry))

    def test_core_required_rules_preserved(self):
        for path in ('docs/CORE.en.md', 'docs/CORE.zh-TW.md'):
            ids = OverlayParityTests.rule_ids(ROOT / path)
            self.assertEqual(ids, ['[C%02d]' % i for i in range(1, 14)])
        self.assertIn('PR-only', (ROOT / 'docs/CORE.en.md').read_text())

    @staticmethod
    def normalized_core(path, heading):
        body = (ROOT / path).read_text(encoding='utf-8').split(heading, 1)[1]
        lines = [re.sub(r'^- (\[C\d+\] )?', '', line).strip() for line in body.splitlines()]
        return '\n'.join(line for line in lines if line) + '\n'

    def test_core_text_matches_pinned_digests(self):
        pins = json.loads((ROOT / 'docs/CORE-SOURCE.json').read_text(encoding='utf-8'))['rules_sha256']
        for lang, path, heading in (('en', 'docs/CORE.en.md', '# Execution rules'),
                                    ('zh-TW', 'docs/CORE.zh-TW.md', '# 執行規則')):
            with self.subTest(lang=lang):
                digest = hashlib.sha256(self.normalized_core(path, heading).encode('utf-8')).hexdigest()
                self.assertEqual(digest, pins[lang], 'core rules changed without updating CORE-SOURCE.json')

    def test_profile_rules_tag_relations_to_existing_shared_rules(self):
        registry = json.loads((ROOT / 'profiles/REGISTRY.json').read_text())
        shared = set()
        for path in ('docs/CORE.en.md', 'docs/TESTING.en.md', 'docs/RELEASE.en.md'):
            shared.update(i.strip('[]') for i in OverlayParityTests.rule_ids(ROOT / path))
        relations = '|'.join(registry['relations'])
        prefixes = []
        for item in registry['profiles']:
            folder = ROOT / Path(item['manifest']).parent
            profile = json.loads((ROOT / item['manifest']).read_text())
            prefixes.append(profile['rule_prefix'])
            for name in (profile['entry'], profile['human_reference']):
                text = (folder / name).read_text(encoding='utf-8')
                tagged = re.findall(r'^- \[([A-Z]+)\d{2}\] \(([^)]*)\)', text, re.M)
                with self.subTest(profile=item['id'], file=name):
                    self.assertTrue(tagged)
                    self.assertEqual(len(tagged), len(re.findall(r'^- \[', text, re.M)), 'untagged rule')
                    for prefix, relation in tagged:
                        self.assertEqual(prefix, profile['rule_prefix'])
                        match = re.fullmatch(r'(%s)(?: ([A-Z]+\d{2}(?:\.\d{2})?))?' % relations, relation)
                        self.assertIsNotNone(match, relation)
                        self.assertEqual(match.group(1) == 'adds', match.group(2) is None, relation)
                        if match.group(2):
                            self.assertIn(match.group(2), shared, 'relation must reference an existing shared rule')
        self.assertEqual(len(prefixes), len(set(prefixes)))

    def test_root_entries_route_to_core_and_profile(self):
        registry = json.loads((ROOT / 'profiles/REGISTRY.json').read_text())
        manifests = {p['id']: p['manifest'] for p in registry['profiles']}
        for entry, pid in registry['root_entries'].items():
            text = (ROOT / entry).read_text(encoding='utf-8')
            profile_entry = str(Path(manifests[pid]).parent / json.loads((ROOT / manifests[pid]).read_text())['entry'])
            with self.subTest(entry=entry):
                self.assertIn('docs/CORE.en.md', text)
                self.assertIn(profile_entry, text)
                self.assertLessEqual(len(text.encode()), 3500)
                self.assertIsNone(re.search(r'[\u3400-\u9fff]', text))
        claude = (ROOT / 'CLAUDE.md').read_text(encoding='utf-8')
        self.assertIn('@docs/CORE.en.md', claude)
        self.assertIn('@profiles/claude-code/CLAUDE.md', claude)
        self.assertEqual(re.findall(r'\[[A-Z]+\d{2}\]', claude), [], 'CLAUDE.md must only route')

if __name__ == '__main__':
    unittest.main()
