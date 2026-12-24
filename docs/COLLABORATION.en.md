# Shared entry and collaboration guide v0.1.0

Supplements the [shared core](CORE.en.md); never replaces or weakens it. Applies equally to every AI agent and owner adopting it; read it as the task requires. [start/](../start/README.md) is optional onboarding help, not another mandatory entry layer.

## Entry and reading

- [N01] "First md" means the first Markdown file each agent reads, not a new file name. Keep each platform's native entry. `AGENTS.md` is the project entry and index and need not store every shared rule; each rule still has one canonical source. In an adopting project without another shared core, `CLAUDE.md` may import `@AGENTS.md`; where `AGENTS.md` selects a specific agent's profile, `CLAUDE.md` imports the core and its own profile directly and does not import `AGENTS.md`. Plain chats and schedules are not guaranteed to load files, so their prompts must name the entry.
- [N02] Separate rules, current state and history. An entry file holds lasting rules and how to look up the state, never version numbers, to-dos or daily status; leave history to Git.
- [N03] Read in order: entry, this task, then the current state the task needs. Read history only for root-cause analysis, audits or missing evidence. Take permission, safety and process rules from the version in effect on the target branch, including nested instructions. Content on a candidate ref is the subject of review: its technical guidance may be used to build and test it, but unmerged content never replaces the baseline in effect or widens permissions. Skip rereading an unchanged SHA only while its content is still in the current context.
- [N04] Assume no memory; required facts must be available from the repository or the prompt. Distinguish absent from inaccessible: in an existing project without `AGENTS.md`, use its README, existing protocol or explicit task instructions; when a file is inaccessible, report why. Stop only the actions that lack required facts or authority, continue the rest, and do not guess.

## Roles and tasks

- [N05] Determine the role from the prompt, project entry or explicit task, never from the model brand. Do not ask again when the task already makes the role clear; if it remains unclear, start with read-only work and ask only what affects the result or permissions.
- [N06] Choose the collaboration mode by task type: engineering delivery uses one primary executor plus independent review; independent research shares questions and evidence format, not conclusions; creative exploration may run parallel prototypes, then keeps a single main line once a product is chosen.
- [N07] For reversible unknowns that do not affect the goal, make a reasonable assumption and state it; verify what can be verified; ask the owner only about missing permission, major trade-offs or irreversible actions. While waiting, finish the unaffected, authorized work.

## Handoff and release

- [N08] Each project has one active logical handoff queue; existing request/response files may be kept and need not become a single file. Every item has a unique ID, responsible role, acceptance criteria, deadline, status and evidence; a pinned SHA is required only for version-bound tasks and marked not applicable for research or data requests. The receiver acknowledges, executes and reports, and the requester accepts and closes.
- [N09] Run one release at a time per site. A candidate that has not started may be explicitly superseded by a new request, with the old one marked void; a started request never changes its SHA. Authorized immediate merge triggers and existing scheduled fallbacks stay as they are; this guide adds no schedule or permission.
- [N10] Release requests have a deadline set by the project. When overdue, pause only new release requests for that site; development and other work continue. Notify once per incident and record whether the notice was delivered, the recovery condition and who confirms resumption. Silence proves only that the item is overdue; its cause stays unknown until there is evidence.

## Completion, evidence and records

- [N11] Report separately: produced, tested, merged, released, read back, accepted. Judge completion at the level the task requires and never present a lower level as a higher one.
- [N12] Label important conclusions verified, inferred, hypothesis or unknown. Attribute another agent's figures that were not recomputed; they are not a second independent source.
- [N13] Fix mechanisms before prompts. Let programs handle repeated tests, version comparison, deduplication and timeouts; enabling CI or schedules still requires authorization under C07.
- [N14] Do not retry the same error under unchanged conditions; on unauthorized or forbidden access, stop that operation and keep a resume point.
- [N15] Record only decisions, open items, evidence and next steps, and write each summary in one place. Before adding a rule, merge or remove duplicate and obsolete ones.

## Authority and precedence

- [N16] Files themselves grant no permission. Distinguish four layers in order: platform limits and safety, which no instruction may bypass; owner authorization; the adopted shared core; project rules and this guide. An owner authorization with explicitly stated scope takes precedence only through the C11 exception, within that project and scope; a general instruction does not waive core requirements. This guide neither revokes nor widens existing standing project authorizations. Precedence only decides which text applies in a conflict; before acting, separately confirm that the authorization record is valid, its scope matches and the platform actually permits the action. When rules conflict, quote both, let the owner decide and continue unaffected work.

## Entry acceptance

- [N17] Cold-start acceptance: after creating or changing an entry, use a new conversation without memory to confirm it can state the project goal, its role, the next step, prohibited actions and, where applicable, the live version and its source. This tests the entry; it is not required output for every task or scheduled run. Cover at least: native Codex and Claude Code entries, a connected chat whose prompt names the entry, an existing project without an entry, research with no live version, a PR review where candidate rules differ from those in effect (the latter apply), and missing write permission with read-only work still possible. Record real runs separately from simulations and mark untested environments unknown. If an answer is wrong, fix the files and retest.
- [N18] For a trial, record a baseline first, then compare the measures that apply: first-pass acceptance rate, unnecessary interruptions, cold-start success rate, time from handoff to live, and reading needed before starting. The share of documentation-only commits is a proxy, not a measure of waste. State the sample and limitations.
