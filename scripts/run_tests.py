"""Run unittest with explicit counts. No network; JSON on stdout."""
import argparse
import json
import os
import sys
import unittest
from pathlib import Path


class CountedResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.passed = 0

    def addSuccess(self, test):
        super().addSuccess(test)
        self.passed += 1


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--skip-manifest', action='store_true')
    parser.add_argument('--manifest-only', action='store_true')
    args = parser.parse_args()
    if args.skip_manifest and args.manifest_only:
        parser.error('cannot skip the only selected test')
    os.environ.pop('AI_DEV_EVIDENCE_REFRESH', None)
    if args.skip_manifest:
        os.environ['AI_DEV_EVIDENCE_REFRESH'] = '1'
    root = Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(root / 'tests'))
    loader = unittest.TestLoader()
    suite = (loader.loadTestsFromName('test_hardening.EvidenceTests') if args.manifest_only
             else loader.discover(str(root / 'tests')))
    result = unittest.TextTestRunner(stream=sys.stderr, verbosity=2, resultclass=CountedResult).run(suite)
    report = {'ran': result.testsRun, 'passed': result.passed,
              'failures': len(result.failures), 'errors': len(result.errors),
              'skipped': len(result.skipped), 'expected_failures': len(result.expectedFailures),
              'unexpected_successes': len(result.unexpectedSuccesses)}
    print(json.dumps(report, sort_keys=True))
    return 0 if result.wasSuccessful() else 1


if __name__ == '__main__':
    raise SystemExit(main())
