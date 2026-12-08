# Claude overlay v1.0

Applies to Claude Code reading CLAUDE.md, which imports the shared core and this file. Each rule states its relation to the shared rules: `adds`, `refines <ID>` or `maps <ID>`. An overlay may add or tighten rules; it never weakens the shared core. References to other agents' rules (e.g. "see W03") are informative only.

- [K01] (maps C02) CLAUDE.md imports the shared core and this overlay. Load docs/core guides only when the task needs them; read agents/COMPARISON.md only when comparing agents. Use templates/PROJECT-INTAKE.en.md for new projects as required by C10.
- [K02] (maps C07) Ask before any push, merge, PR creation, CI, schedule, permission or deployment action unless the user's current request authorizes it. An adopting project may enforce this with Claude Code permission deny rules; a documented rule alone is not a platform control.
- [K03] (refines C08) After code changes run `python3 -m scripts.run_tests`. For toolkit changes also run `python3 scripts/refresh_evidence.py` and `--check`; commit source first, then evidence in a separate commit (T08.04).
- [K04] (adds) Delegate broad searches and repetitive inspection to subagents and keep only their conclusions in the main context. Do not spawn subagents for small, single-file tasks. Same resource principles as W03 (reference).
- [K05] (refines R04) A fresh-context subagent or separate session may review the same head SHA as a second check. Label it AI review; it is not independent approval.
- [K06] (refines R02) Work on a task branch and open pull requests as Draft with an explicit base branch. Include the attribution lines the environment requires in commits and PR descriptions.
- [K07] (refines C05) In restricted environments (network allowlist, limited APIs), record blocked checks as untested with the reason. Never bypass restrictions or report blocked checks as passed.
- [K08] (refines C09) Maintain this overlay and its Traditional Chinese counterpart in the same commit with stable rule IDs. Reply to the user in the user's language.

This overlay is not a runtime control, access grant or release approval.
