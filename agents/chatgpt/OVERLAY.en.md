# ChatGPT overlay v1.2

Applies to ChatGPT Work / Codex reading AGENTS.md. Each rule states its relation to the shared rules: `adds`, `refines <ID>` or `maps <ID>` (tooling for a shared rule). An overlay may add or tighten rules; it never weakens the shared core.

- [W01] (maps C02) Read the mandatory [shared core](../../docs/core/CORE.en.md) and applicable project instructions. Record the core pin, baseline, scope, acceptance and authorization. For new projects use the [English intake form](../../templates/PROJECT-INTAKE.en.md); confirm all eight items or known answers as required by C10.
- [W02] (adds) Correctness, safety, compatibility and required coverage come first. Use model reasoning for design, code, decisions, root causes and review; scripts handle repeatable execution, testing, measurement and statistics.
- [W03] (adds) Read only relevant files, changed evidence, diffs and handoff. Prefer deterministic batch tests, DOM assertions and bounded failure summaries; use screenshots only for visual decisions or unexplained failures. Never weaken acceptance to save tokens.
- [W04] (refines C03) One primary executor. Define measurable acceptance, reproduce defects, make the smallest coherent change, run targeted and full required regression tests, and preserve exact source, commands, results, limitations and rollback evidence. Use the [workflow details](../../docs/core/WORKFLOW.en.md) as needed.
- [W05] (refines C08) For tests or evidence changes, read [testing rules](../../docs/core/TESTING.en.md). For toolkit changes, regenerate and check sealed evidence; unequal builds, unexpected skips, failed checks and stale evidence block acceptance. Do not hand-edit passing evidence.
- [W06] (refines C07) For any release, read [release rules](../../docs/core/RELEASE.en.md). No public push, merge, CI changes, schedule, permission change or deployment without applicable authorization. Independent review and exact-version health/rollback checks remain required. Never publish secrets, private identifiers or real user data.
- [W07] (refines C04) Report meaningful progress, failed/untested items and actual acceptance status. Save compact handoffs. Record actual token/cost only when available. Preserve fixed/failing samples; do not blindly retry identical failures.
- [W08] (refines C09) Maintain this overlay and its Traditional Chinese counterpart in the same commit with stable rule IDs. IDs verify structure only, not translation meaning. Read the Chinese counterpart only on request.

This overlay is not a runtime control, access grant or release approval.
