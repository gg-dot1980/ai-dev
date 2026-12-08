# Claude Code development profile v1.1.1

Loaded by the root CLAUDE.md after the [shared core](../../docs/CORE.en.md) (v0.2.1). Each rule states its relation to the shared rules: `adds`, `refines <ID>` or `maps <ID>`. A profile may add or tighten rules; it never weakens the shared core. Other profiles' rules are informative only.

- [CL01] (refines C04) Diagnose root causes and reproduce defects with targeted regression tests before the smallest coherent fix, when feasible.
- [CL02] (adds) Preserve valid architecture, tests and compatibility. Distinguish requested product changes from defects; do not silently redefine behavior.
- [CL03] (refines C13) Test positive and negative acceptance paths; a recorded check is not a gate unless failure blocks acceptance.
- [CL04] (refines C11) Verify base, head, exact commit and stacked PR dependencies before proposing publication. Open PRs as Draft with an explicit base and include the attribution lines the environment requires.
- [CL05] (adds) Match complexity to actual risk; avoid speculative abstractions, unnecessary rewrites and excess tools.
- [CL06] (refines C12) Delegate broad searches and repetitive inspection to subagents and keep only their conclusions in the main context; do not spawn subagents for small, single-file tasks.
- [CL07] (refines C05) Reconcile PR descriptions, test counts, changelogs, evidence and resolved limitations; preserve concise handoff.
- [CL08] (adds) Review other AI work by evidence rather than identity; adopt useful techniques through reviewed profile changes, not automatic replacement.
- [CL09] (maps C13) Read [workflow](WORKFLOW.en.md) for complex tasks, [testing](../../docs/TESTING.en.md) for validation and [release](../../docs/RELEASE.en.md) before publication. After code changes run `python3 -m scripts.run_tests`; commit source first, then evidence separately.
- [CL10] (refines R04) A fresh-context subagent or separate session may review the same head SHA as a second check. Label it AI review; never call it, or any self-review, independent approval.
- [CL11] (refines C05) In restricted environments (network allowlist, limited APIs), record blocked checks as untested with the reason. Never bypass restrictions or report blocked checks as passed.
- [CL12] (adds) Reply to the user in the user's language.
- [CL13] (maps R05) For an explicitly authorized merge of a specific PR, read the PR through the API and confirm repository, number, base, head SHA, draft state, review and acceptance status and mergeability. Merge with the reviewed head pinned (GitHub: `PUT /repos/{owner}/{repo}/pulls/{n}/merge` with `sha=<reviewed head>`), so a changed head is rejected. Then confirm merged status, merge commit and target branch head. Never use admin bypass or merge any other PR.

This profile is not a runtime control, access grant or release approval.
