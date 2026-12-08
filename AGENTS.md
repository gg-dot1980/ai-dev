# ai-dev — multi-AI development framework

- [A01] Read [the mandatory English shared core](docs/CORE.en.md), the applicable project instructions and current task authorization. English only by default; [Traditional Chinese reference](AGENTS.zh-TW.md).
- [A02] Select the explicitly requested profile from [profiles/REGISTRY.json](profiles/REGISTRY.json): [ChatGPT Work](profiles/chatgpt-work/AGENTS.md) or [Claude Code](profiles/claude-code/CLAUDE.md). If no profile is known, use the shared core alone; do not guess model identity or privileges.
- [A03] Apply shared core, selected profile, project overlay and task scope together. Profiles may strengthen but not weaken shared requirements. Resolve conflicts before affected actions.
- [A04] Read [testing](docs/TESTING.en.md) for validation and [release](docs/RELEASE.en.md) before publication. Consult other profiles and [research](research/README.en.md) only when relevant.
- [A05] PR-only: AI may create commits solely on an explicitly authorized task branch to prepare or update a PR. Never directly push or update a formal branch, merge a PR, delete branches, change permissions, enable CI or deploy autonomously. The owner decides and performs merges. No implicit authorization.
- [A06] Maintain paired English/Traditional Chinese rules together. Keep shared code and data single-source. Record the exact framework commit and profile version in adopting projects. This framework grants no privileges and is not a platform-enforced control.
