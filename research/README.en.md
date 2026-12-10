# Cross-profile learning

Optional, not execution policy. Record generic, synthetic or explicitly publishable evidence only. Each pattern records ID, problem, method, validation, limitations, adoption status by profile. Compare equivalent tasks, baseline, environment and coverage; record actual usage only if measured. A reviewed PR is required to promote a pattern into a profile or shared core.

- PAT-001: reproduce a race with a focused repeated regression, then minimal fix; verify normal behavior.
- PAT-002: deterministic batch tests and bounded failure summaries, not model-mediated repetition.
- PAT-003: test that failed acceptance conditions actually block release; verify exact candidate.
- PAT-004: consolidate agent memory: source-tagged extraction, deduplication, reconciliation through a deterministic policy gate, protected decay, a candidate lifecycle and journal-based checkpoints; see [memory consolidation](MEMORY-CONSOLIDATION.en.md).
- PAT-005: preflight authorization: check user grant, platform permission and runtime capability separately before event-driven work, fail closed without an answer, and revalidate at every event; see [preflight authorization](AUTHORIZATION.en.md).

These are proposed transferable patterns, not measured benchmark claims.
