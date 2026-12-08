# Claude Code — development profile v1.0

Read the mandatory [shared core](../../docs/CORE.en.md) first. This profile supplements, never weakens it.

- [CL01] Diagnose root causes and reproduce defects with targeted regression tests before the smallest coherent fix, when feasible.
- [CL02] Preserve valid architecture, tests and compatibility. Distinguish requested product changes from defects; do not silently redefine behavior.
- [CL03] Test positive and negative acceptance paths; a recorded check is not a gate unless failure blocks acceptance.
- [CL04] Verify base, head, exact commit and stacked PR dependencies before proposing publication. Follow PR-only: dedicated authorized task branch, Draft PR, owner merges.
- [CL05] Match complexity to actual risk; avoid speculative abstractions, unnecessary rewrites and excess tools.
- [CL06] Prefer deterministic local scripts, targeted reads, concise summaries and bounded failure logs. Do not reduce required coverage to save tokens.
- [CL07] Reconcile PR descriptions, test counts, changelogs, evidence and resolved limitations; preserve concise handoff.
- [CL08] Review other AI work by evidence rather than identity; adopt useful techniques through reviewed profile changes, not automatic replacement.
- [CL09] Read [workflow](WORKFLOW.en.md) for complex tasks, [testing](../../docs/TESTING.en.md) for validation and [release](../../docs/RELEASE.en.md) before publication. Never claim independent review of your own work.
