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


class AgentRegistryTests(unittest.TestCase):
    """Registry-driven structure checks for the shared core, guides and per-agent overlays."""

    @classmethod
    def setUpClass(cls):
        cls.registry = json.loads((ROOT / 'agents' / 'REGISTRY.json').read_text(encoding='utf-8'))
        cls.prefixes = [cls.registry['core']['prefix']] + [g['prefix'] for g in cls.registry['shared_guides']] \
            + [a['prefix'] for a in cls.registry['agents'].values()]

    def rule_ids(self, path):
        pattern = r'\[((?:%s)\d{2}(?:\.\d{2})?)\]' % '|'.join(map(re.escape, self.prefixes))
        return re.findall(pattern, (ROOT / path).read_text(encoding='utf-8'))

    def pairs(self):
        yield self.registry['core']
        yield from self.registry['shared_guides']
        for agent in self.registry['agents'].values():
            yield agent['overlay']

    def test_prefixes_are_unique(self):
        self.assertEqual(len(set(self.prefixes)), len(self.prefixes))

    def test_registered_files_exist_and_are_released(self):
        released = set(json.loads((ROOT / 'scripts' / 'release_files.json').read_text()))
        paths = [self.registry['core']['pin']] + [a['entry'] for a in self.registry['agents'].values()]
        for pair in self.pairs():
            paths += [pair['en'], pair['zh-TW']]
        for path in paths:
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())
                self.assertIn(path, released)

    def test_translation_rule_ids_match_in_order(self):
        for pair in self.pairs():
            with self.subTest(en=pair['en']):
                left, right = self.rule_ids(pair['en']), self.rule_ids(pair['zh-TW'])
                self.assertTrue(left, 'missing rule IDs')
                self.assertEqual(len(set(left)), len(left), 'duplicate rule ID')
                self.assertEqual(left, right, 'structure mismatch; semantic review is separate')

    def test_overlay_rules_use_own_prefix_and_valid_relations(self):
        known = set()
        for pair in [self.registry['core'], *self.registry['shared_guides']]:
            known.update(self.rule_ids(pair['en']))
        relations = '|'.join(self.registry['relations'])
        for name, agent in self.registry['agents'].items():
            for lang in ('en', 'zh-TW'):
                text = (ROOT / agent['overlay'][lang]).read_text(encoding='utf-8')
                rules = re.findall(r'^- \[([A-Z]+)\d{2}\] \(([^)]*)\)', text, re.M)
                bullets = re.findall(r'^- \[', text, re.M)
                with self.subTest(agent=name, lang=lang):
                    self.assertTrue(rules)
                    self.assertEqual(len(rules), len(bullets), 'every overlay rule needs a relation tag')
                    for prefix, relation in rules:
                        self.assertEqual(prefix, agent['prefix'])
                        match = re.fullmatch(r'(%s)(?: ([A-Z]\d{2}(?:\.\d{2})?))?' % relations, relation)
                        self.assertIsNotNone(match, relation)
                        if match.group(1) == 'adds':
                            self.assertIsNone(match.group(2))
                        else:
                            self.assertIn(match.group(2), known, 'relation must reference an existing shared rule')

    def test_entries_are_compact_english_routers(self):
        for name, agent in self.registry['agents'].items():
            entry = (ROOT / agent['entry']).read_text(encoding='utf-8')
            with self.subTest(agent=name):
                self.assertLessEqual(len(entry.encode()), agent['max_entry_bytes'])
                self.assertIsNone(re.search(r'[\u3400-\u9fff]', entry))
                self.assertIn(self.registry['core']['en'], entry)
                self.assertIn(agent['overlay']['en'], entry)
                self.assertEqual(re.findall(r'\[[A-Z]\d{2}\]', entry), [], 'entry files must not hold rules')


class CorePinTests(unittest.TestCase):
    """Core rule text must match the reviewed digests in docs/core/CORE-PIN.json (offline check)."""

    @staticmethod
    def normalized_rules(path, heading):
        body = (ROOT / path).read_text(encoding='utf-8').split(heading, 1)[1]
        lines = [re.sub(r'^- (\[C\d+\] )?', '', line).strip() for line in body.splitlines()]
        return '\n'.join(line for line in lines if line) + '\n'

    def test_core_matches_pinned_digests(self):
        pins = json.loads((ROOT / 'docs' / 'core' / 'CORE-PIN.json').read_text(encoding='utf-8'))['rules_sha256']
        for lang, path, heading in (('en', 'docs/core/CORE.en.md', '# Execution rules'),
                                    ('zh-TW', 'docs/core/CORE.zh-TW.md', '# 執行規則')):
            with self.subTest(lang=lang):
                text = self.normalized_rules(path, heading)
                self.assertEqual(hashlib.sha256(text.encode('utf-8')).hexdigest(), pins[lang],
                                 'core rules changed without updating CORE-PIN.json')

if __name__ == '__main__':
    unittest.main()
