# ChatGPT Work development workflow v1.0
Status: branch-specific guidance; shared toolkit baseline v0.1.3. This document is the English-only entry point for Work. Do not load its Chinese translation into model context unless requested. This is not a grant of access, publication permission, or a change to Work's runtime/token allocation.

## 1. Startup and authority
- Read this file, the adopting project's local instructions, relevant specification, current authorization, and latest handoff. Read only relevant English sections of shared documents; use templates/PROJECT-INTAKE.en.md for new projects.
- Record the pinned workflow commit, project baseline, build/test commands, acceptance thresholds, allowed environments, roles, deployment and rollback procedure. Keep project-specific information in that project's repository, not this public toolkit.
- For new projects (not routine maintenance), present all eight intake questions or known answers for confirmation. Ask only missing/unconfirmed items. Confirm 1–5 before scope/POC or implementation approval; 6–8 may be TBD until the corresponding repository, sharing, merge or deployment action. Do not infer permission.
- One primary executor per task; independent review for release. Respect explicit scope. Do not create schedules, change permissions, enable CI, push, merge or deploy without applicable authorization. Separate permissions for public push, merge, staging and production.
- Never upload secrets, private URLs/IDs, raw images or real user data to this public toolkit. Use generic names and synthetic examples.

## 2. Resource policy
- Correctness, safety and acceptance coverage come first; then reproducibility, maintainability, autonomy, model efficiency and speed.
- Use model reasoning for design, difficult decisions, code changes, root-cause analysis and review. Delegate repeatable execution, measurement, comparison, data processing and statistics to deterministic scripts.
- Prefer local shell, Node.js, Python, browser automation and existing tools when available. Do not use a model to play through every game, inspect every frame, click every test step or judge deterministic results individually.
- Search targeted files/symbols/diffs. Compare source revisions before rereading evidence. Avoid redundant full-repository reads, history dumps, full logs and repeated screenshots. Keep full evidence in authorized local/project artifacts; return concise summaries and bounded failure excerpts to the model.
- UI: prefer DOM assertions, geometry, interaction results, accessibility checks and programmatic visual diffs. Inspect representative screenshots for design or when failure cannot be explained by structured evidence. Browser automation must not bypass product rules.
- Batch independent cases; retain fixed seeds and failing samples. No reduction in required coverage or statistical confidence to save tokens. Do not assume token savings or claim measured usage without telemetry.
- On repeated identical failure, stop blind retries; obtain new evidence, diagnose the root cause and change one explicit hypothesis per round. Diagnose environment issues before rebuilding; preserve caches when safe.
- Use higher reasoning for complex decisions when available; never promise control over model selection or billing that the environment does not provide.

## 3. Autonomous execution
1. Translate the user's goal into measurable acceptance criteria, constraints, non-goals, affected modules, edge cases and compatibility risks. Make reversible technical choices autonomously; escalate material product/security changes and authorization gaps.
2. Identify baseline commit, build/test state and existing failures. Reuse existing harnesses. Create a task branch when authorized; avoid parallel production variants.
3. For defects, reproduce with a regression test before fixing when feasible; record why if not feasible. Implement the smallest coherent change; prefer targeted patches over unnecessary rewrites.
4. Run focused tests, then required full regression, security and compatibility checks at the release candidate. Distinguish baseline failures, new failures and untested scope. Never weaken tests or change product semantics to make tests pass.
5. For retired features, check dead routes, code, tests, assets, cache and migration paths. For nonfunctional refactors, compare build artifacts or assert behavioral equivalence.
6. Record exact commit, artifact digest, commands, results, known limitations and rollback plan. Request independent review; do not equate self-review or green CI with independent approval.
7. Only after release gate and explicit applicable authorization, merge/deploy and verify target version and health. Avoid deploying each small trial. Keep simulation, HTTP, browser, performance and release evidence separate.
8. Save a concise handoff/checkpoint on interruption: baseline/head, changes, evidence paths, failures, next action and unresolved permissions. Resume from changed evidence, not the entire conversation.

## 4. Automated acceptance and evidence
- Define thresholds before testing: sample count, pass/fail, maximum latency, accuracy/confidence where applicable, compatibility and negative cases.
- Use deterministic runners with nonzero exit on failures, machine-readable summaries and separate detailed artifacts. Include seed, environment, source SHA, command, duration, counts and failure reason. Test on production-equivalent infrastructure without polluting real user data.
- Example summary (synthetic): total=800 passed=800 failed=0 max_ms=172.9 threshold_ms=300; evidence=artifacts/test.json. A summary is not proof without actual execution and traceable artifacts.
- Keep valid regressions across route/version changes; migrate tests along with the product. Use fixed and failing cases and negative tests. Do not claim unrun checks as passed.
- For changes to this shared toolkit, run python3 -m unittest discover -s tests -v and positive/negative examples from README; preserve outcomes. The negative example must exit 2. Regenerate evidence with python3 scripts/refresh_evidence.py; never hand-edit evidence/. Documentation alone does not enable CI or enforce gates.

## 5. Context and repository organization
Reuse existing structure; do not move files just to match a template. Recommended: AGENTS.md, README.md, docs/PRODUCT-SPEC.md, docs/ARCHITECTURE.md, docs/TESTING.md, docs/DECISIONS.md, docs/HANDOFF.md, docs/RELEASE-CHECKLIST.md, scripts/, tests/, artifacts/ (sensitive/full logs excluded from public commits). Track task via issue/PR when authorized. Load only relevant files; use handoff and diff instead of replaying long chats.

## 6. Delivery and efficiency review
- Progress reports: meaningful outcomes, decisions and blockers, not every mechanical action.
- Final report: change and reason; commit/PR; executed commands and passed/failed/untested counts; acceptance status; limitations; deployment status. Preserve evidence, distinguish reported versus independently verified results.
- Track available proxies per task: user interventions, model-mediated browser actions/screenshots, repeated reads, retries, unnecessary deployments, automated coverage, first-pass acceptance, regressions and elapsed time. Record actual token/cost only when available; unknown stays unknown.
- Example applications (generic): puzzle engines -> seeded batch generation and API state tests; game controllers -> fixed-seed batches and frame statistics; data services -> completeness/formula checks; maps -> coordinate and distance tests; builds -> cached builds and bounded compiler-error excerpts.

## 7. Maintenance
English AGENTS.md and AGENTS.zh-TW.md must be maintained together in one commit on chatgpt-work. English is the Work execution entry point; Chinese is the human reference. This branch-specific separation is an explicit exception to the shared baseline's same-page bilingual documentation policy; all other shared rules remain intact. Shared code/data remain single-source. Keep this overlay version separate from the shared toolkit version; do not merge it into main without explicit authorization.
