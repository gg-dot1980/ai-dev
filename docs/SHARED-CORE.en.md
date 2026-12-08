# Mandatory shared core — pinned upstream

Source: main @ cb26080f6549a420e784b83a410e28e142191f3c, upstream AGENTS.md blob cd624117cf3249d2acdb34d9345bb066283cabda. See CORE-SOURCE.json for the sync procedure. Rule IDs are added for structure; original rule text follows. The explicitly authorized Work-branch language split is the sole documentation-format exception; security, intake, evidence and authorization rules remain unchanged.

# Execution rules

- [C01] Remain project-agnostic by default: use generic names and synthetic data in documentation, examples and evidence; do not add source-project names, identifiers, routes or project-specific acceptance details.

- [C02] Read README, SPEC and the current task authorization first; identify objectives, acceptance and prohibited scope.
- [C03] Assign one primary executor per task. Compare source versions before rereading changed evidence.
- [C04] Test one explicit hypothesis per round; retain fixed and failing samples. Obtain new evidence before retrying the same error under unchanged conditions.
- [C05] Keep changes and failures traceable. Never conflate simulation, HTTP, browser, application performance and publication acceptance.
- [C06] Do not upload images, secrets, private URLs/IDs or real user data. Examples use synthetic data only.
- [C07] Do not independently add schedules, change permissions, enable CI, push, merge or deploy. Publication requires specific authorization and verification.
- [C08] Run `python3 -m unittest discover -s tests -v` and the positive/negative examples. Preserve actual outcomes; never claim an unverified success.

- [C09] Every future ai-dev documentation change must update full Traditional Chinese and English together on the same page in the same change; shared code and data remain single-source. Only `templates/PROJECT-INTAKE.zh-TW.md` and `templates/PROJECT-INTAKE.en.md` are explicitly exempted as separate language files; update both together.

## Mandatory AI project intake

- [C10] When AI initiates a new project (not merely browsing or maintaining an existing project), it MUST present all eight questions or prefilled answers for confirmation, directly ask the user for every missing or unconfirmed answer (questions may be batched), and record replies and open items. Reuse explicitly provided answers without asking again; do not guess or imply authorization. Confirm questions 1–5 before treating scope or a POC plan as agreed, or implementation as approved. Questions 6–8 may be explicitly marked TBD, but must be resolved before relevant repository, sharing, merge or deployment actions. If the user is unavailable, list unanswered items and stop before those steps.
