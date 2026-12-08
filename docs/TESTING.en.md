# Shared testing and evidence v0.2.0

## [T04] Automated acceptance and evidence
- [T04.01] Define thresholds before testing: sample count, pass/fail, maximum latency, accuracy/confidence where applicable, compatibility and negative cases.
- [T04.02] Use deterministic runners with nonzero exit on failures, machine-readable summaries and separate detailed artifacts. Include seed, environment, source SHA, command, duration, counts and failure reason. Test on production-equivalent infrastructure without polluting real user data.
- [T04.03] Example summary (synthetic): total=800 passed=800 failed=0 max_ms=172.9 threshold_ms=300; evidence=artifacts/test.json. A summary is not proof without actual execution and traceable artifacts.
- [T04.04] Keep valid regressions across route/version changes; migrate tests along with the product. Use fixed and failing cases and negative tests. Do not claim unrun checks as passed.
- [T04.05] For changes to this shared toolkit, run python3 -m unittest discover -s tests -v and positive/negative examples from README; preserve outcomes. The negative example must exit 2. Regenerate evidence with python3 scripts/refresh_evidence.py; never hand-edit evidence/. Documentation alone does not enable CI or enforce gates.

## [T08] Toolkit evidence gates

- [T08.01] The reviewed release inventory is scripts/release_files.json; include every approved tracked file except the self-referential manifest. Review and stage new approved paths before generation. A Git checkout must match the inventory plus the manifest. Untracked files are never scanned or copied. Reject unsafe paths, symlinks and common secret-file names; inventory membership is not a content or secret scan.
- [T08.02] Run python3 scripts/refresh_evidence.py. Two clean copies of exactly the approved bytes must each pass unit tests (only the manifest test may be intentionally skipped while evidence is stale), positive example exit 0 and corrupt example exit 2. Actual candidate SHA-256 must match both copies and their reported candidate digest. Source bytes must not change during testing.
- [T08.03] Seal evidence in the isolated copy, run the full unit suite including the manifest test with zero skips, record that result, reseal, recheck and verify the final root manifest. Failed or incomplete evidence must not be accepted.
- [T08.04] Run python3 scripts/refresh_evidence.py --check to validate saved evidence and exact source hashes; this checks consistency, not trusted provenance or a new test execution. Run python3 -m scripts.run_tests for explicit counts. Never manually claim passing evidence. A draft may record pending execution, but its gate must return nonzero. Commit source changes first, then regenerate and commit evidence separately, so source_commit names the tested commit and source_matches_commit is true.
- [T08.05] Stable IDs and English-only entry size are automated structural checks; translation meaning needs independent human or AI review. Before final acceptance, verify exact Git commit and evidence bytes on a clean checkout.
