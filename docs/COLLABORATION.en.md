# Shared entry and collaboration guide v0.1.0

Supplements the [shared core](CORE.en.md); never replaces or weakens it. Applies to every AI agent and the owner. To begin a task, see [start/](../start/README.md).

## Entry and reading

- [N01] "First md" means the first Markdown file each agent reads, not a new file name. Use the platform's native entry and keep shared rules only in the root `AGENTS.md`; `CLAUDE.md` imports it with `@AGENTS.md` and adds Claude-specific content only. Plain chats and schedules are not guaranteed to load files, so their prompts must name the files to read.
- [N02] Separate rules, current state and history. An entry file holds lasting rules and how to look up the state, never version numbers, to-dos or daily status; leave history to Git.
- [N03] Read in order: entry, current state, this task. Read history only for root-cause analysis, audits or missing evidence. Do not reread sources whose SHA is unchanged.
- [N04] Assume no memory. Required facts must be available from the repository or the prompt; if the entry or state cannot be read, stop and report instead of guessing.

## Roles and tasks

- [N05] The prompt or project entry assigns the role; never infer it from the model brand. Without a role, do read-only work and ask.
- [N06] Choose the collaboration mode by task type: engineering delivery uses one primary executor plus independent review; independent research shares questions and evidence format, not conclusions; creative exploration may run parallel prototypes, then keeps a single main line once a product is chosen.
- [N07] For reversible unknowns that do not affect the goal, make a reasonable assumption and state it; verify what can be verified; ask the owner only about missing permission, major trade-offs or irreversible actions. While waiting, finish the unaffected, authorized work.

## Handoff and release

- [N08] Each project has one active handoff queue. Every item has a unique ID, pinned SHA, responsible role, acceptance criteria, deadline, status and evidence; the receiver acknowledges, executes and reports, and the requester accepts and closes.
- [N09] Run one release at a time per site. A candidate that has not started may be explicitly superseded by a new request, with the old one marked void; a started request never changes its SHA.
- [N10] Every request has a deadline. When overdue, notify the owner once and stop adding release requests; development may continue. Silence proves only that the item is overdue; its cause stays unknown until there is evidence. Each project sets its own deadline.

## Completion, evidence and records

- [N11] Report separately: produced, tested, merged, released, read back, accepted. Judge completion at the level the task requires and never present a lower level as a higher one.
- [N12] Label important conclusions verified, inferred, hypothesis or unknown. Attribute another agent's figures that were not recomputed; they are not a second independent source.
- [N13] Fix mechanisms before prompts. Let programs handle repeated tests, version comparison, deduplication and timeouts; enabling CI or schedules still requires authorization under C07.
- [N14] Do not retry the same error under unchanged conditions; on unauthorized or forbidden access, stop that operation and keep a resume point.
- [N15] Record only decisions, open items, evidence and next steps, and write each summary in one place. Before adding a rule, merge or remove duplicate and obsolete ones.

## Authority and precedence

- [N16] Files grant no permission. Follow, in order, platform limits and safety, the owner's latest explicit instruction, project rules, then this guide. An owner authorization with explicitly stated scope applies under the C11 exception, only within that project and scope; otherwise project rules do not weaken the shared core. When rules conflict, quote both and let the owner decide.

## Entry acceptance

- [N17] Ask a new conversation without memory five questions: project goal, its own role, live version and where that was verified, next step, and prohibited actions. If any answer is wrong or has no source, fix the files and retest instead of explaining in chat.
- [N18] During a trial, compare three measures first: time from handoff to live, share of documentation-only commits, and number of owner interventions. Record a baseline first, with sample and limitations.
