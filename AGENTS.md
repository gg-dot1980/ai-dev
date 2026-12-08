# ChatGPT Work development workflow v1.1

Work-branch toolkit candidate v0.1.4. English execution entry; read the Chinese counterpart only on request.

- [W01] Read the mandatory [English shared core](docs/SHARED-CORE.en.md) and applicable project instructions. Record the pinned core, baseline, scope, acceptance and authorization. For new projects use the [English intake form](templates/PROJECT-INTAKE.en.md); confirm all eight items or known answers as required by the core.
- [W02] Correctness, safety, compatibility and required coverage come first. Use model reasoning for design, code, decisions, root causes and review; scripts handle repeatable execution, testing, measurement and statistics.
- [W03] Read only relevant files, changed evidence, diffs and handoff. Prefer deterministic batch tests, DOM assertions and bounded failure summaries; use screenshots only for visual decisions or unexplained failures. Never weaken acceptance to save tokens.
- [W04] One primary executor. Define measurable acceptance, reproduce defects, make the smallest coherent change, run targeted and full required regression tests, and preserve exact source, commands, results, limitations and rollback evidence. Use the [workflow details](docs/WORKFLOW.en.md) as needed.
- [W05] For tests or evidence changes, read [testing rules](docs/TESTING.en.md). For toolkit changes, regenerate and check sealed evidence; unequal builds, unexpected skips, failed checks and stale evidence block acceptance. Do not hand-edit passing evidence.
- [W06] For any release, read [release rules](docs/RELEASE.en.md). No public push, merge, CI changes, schedule, permission change or deployment without applicable authorization. Independent review and exact-version health/rollback checks remain required. Never publish secrets, private identifiers or real user data.
- [W07] Report meaningful progress, failed/untested items and actual acceptance status. Save compact handoffs. Record actual token/cost only when available. Preserve fixed/failing samples; do not blindly retry identical failures.
- [W08] Maintain English/Traditional Chinese counterparts in the same commit with stable rule IDs. IDs verify structure only, not translation meaning. Review upstream core changes during toolkit maintenance and before release; no automatic synchronization or merge into main.

This overlay is not a runtime control, access grant or release approval. The shared core is separately pinned in docs/CORE-SOURCE.json; its security and authorization rules cannot be weakened by this overlay.
