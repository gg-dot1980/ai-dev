# Mandatory shared core v0.2.2

Single canonical provider-neutral core. Historical origin: main cb26080; no separate Work snapshot is authoritative after migration.

# Execution rules

- [C01] Remain project-agnostic by default: use generic names and synthetic data in documentation, examples and evidence; do not add source-project names, identifiers, routes or project-specific acceptance details.

- [C02] Read README, SPEC and the current task authorization first; identify objectives, acceptance and prohibited scope.
- [C03] Assign one primary executor per task. Compare source versions before rereading changed evidence.
- [C04] Test one explicit hypothesis per round; retain fixed and failing samples. Obtain new evidence before retrying the same error under unchanged conditions.
- [C05] Keep changes and failures traceable. Never conflate simulation, HTTP, browser, application performance and publication acceptance.
- [C06] Do not upload images, secrets, private URLs/IDs or real user data. Examples use synthetic data only.
- [C07] Do not independently add schedules, change permissions, enable CI, push, merge or deploy. Publication requires specific authorization and verification.
- [C08] Run `python3 -m unittest discover -s tests -v` and the positive/negative examples. Preserve actual outcomes; never claim an unverified success.

- [C09] Update English and Traditional Chinese counterparts in the same change. Execution guides may use paired language files; other shared pages retain bilingual navigation. Shared code/data remain single-source.

## Mandatory AI project intake

- [C10] When AI initiates a new project (not merely browsing or maintaining an existing project), it MUST present all eight questions or prefilled answers for confirmation, directly ask the user for every missing or unconfirmed answer (questions may be batched), and record replies and open items. Reuse explicitly provided answers without asking again; do not guess or imply authorization. Confirm questions 1–5 before treating scope or a POC plan as agreed, or implementation as approved. Questions 6–8 may be explicitly marked TBD, but must be resolved before relevant repository, sharing, merge or deployment actions. If the user is unavailable, list unanswered items and stop before those steps.

- [C11] PR-only for all AI (refines C07): never directly push commits or update main, production, release or other formal branches; never force-push or delete branches. When explicitly authorized to prepare a PR, create commits only on its dedicated task branch and open/update a Draft PR. The owner may merge personally or explicitly authorize AI to merge a specific PR after required acceptance checks and independent review of the exact candidate. Before executing an authorized merge, verify repository, PR number, target branch, current head SHA, review and acceptance status, and mergeability; stop if the candidate or approved scope changed, checks are missing or failing, or authorization is unclear. Record the authorization and verify the merged result. Use the normal PR merge mechanism without bypassing protections. No implicit, blanket or recurring merge permission; permission to create/update a PR or merge one PR is not permission to merge another PR or deploy. Exception (scoped owner authorization): when the owner explicitly states both the scope and the authorization (repository, action, conditions), these limits do not apply within that stated scope and per-PR approval need not be repeated. Record the owner's words, date and scope in that project. Stated conditions, expected-head checks and platform protections still apply. It covers only what was named, never another repository or action, or deployment, unless stated; anything unstated or unclear follows the default rules, and the owner may revoke it at any time. Wording elsewhere about merging a specific PR includes this exception.
- [C12] Correctness, safety, compatibility, reproducibility and required test coverage precede resource savings. Read relevant files and bounded outputs; use deterministic automation for repeatable work. Profiles supplement this core; cross-profile techniques are optional until adopted by reviewed changes.
- [C13] For ai-dev changes, follow TESTING.en.md and RELEASE.en.md. Verify exact source, inventory, negative cases and sealed evidence; distinguish untested from passed. Independent review must inspect the exact candidate. No platform enforcement is implied.
