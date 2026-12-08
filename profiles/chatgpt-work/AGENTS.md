# ChatGPT Work development profile v1.2.1

Default profile for AGENTS.md readers (ChatGPT Work, Codex); shared core v0.2.1. English execution entry; read the Chinese counterpart only on request. Each rule states its relation to the shared rules: `adds`, `refines <ID>` or `maps <ID>`. A profile may add or tighten rules; it never weakens the shared core.

- [W01] (maps C02) Read the mandatory [English shared core](../../docs/CORE.en.md) and applicable project instructions. Record the core version, baseline, scope, acceptance and authorization. For new projects use the [English intake form](../../templates/PROJECT-INTAKE.en.md) as required by C10.
- [W02] (refines C12) Use model reasoning for design, code, decisions, root causes and review; scripts handle repeatable execution, testing, measurement and statistics.
- [W03] (refines C12) Prefer deterministic batch tests, DOM assertions and bounded failure summaries; use screenshots only for visual decisions or unexplained failures.
- [W04] (refines C03) One primary executor. Define measurable acceptance, reproduce defects, make the smallest coherent change, run targeted and full required regression tests, and preserve exact source, commands, results, limitations and rollback evidence. Use the [workflow details](WORKFLOW.en.md) as needed.
- [W05] (refines C13) For tests or evidence changes, read [testing rules](../../docs/TESTING.en.md). For toolkit changes, regenerate and check sealed evidence; unequal builds, unexpected skips, failed checks and stale evidence block acceptance. Do not hand-edit passing evidence.
- [W06] (refines C11) For any release, read [release rules](../../docs/RELEASE.en.md). Independent review and exact-version health/rollback checks remain required. Never publish secrets, private identifiers or real user data.
- [W07] (refines C04) Report meaningful progress, failed/untested items and actual acceptance status. Save compact handoffs. Record actual token/cost only when available.
- [W08] (refines C09) Maintain this profile and its Traditional Chinese counterpart in the same commit with stable rule IDs. IDs verify structure only, not translation meaning.
- [W09] (maps R05) For an explicitly authorized merge of a specific PR, confirm repository, number, base, head SHA, draft state, review and acceptance status and mergeability, then merge with the platform's expected-head option (GitHub merge API `sha` parameter) so a changed head is rejected. Confirm merged status and the target branch head afterwards. Never bypass protections or merge any other PR.

This profile is not a runtime control, access grant or release approval.
