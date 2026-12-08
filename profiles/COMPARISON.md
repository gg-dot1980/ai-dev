[繁體中文](#zh-tw) | [English](#english)

<a id="zh-tw"></a>

# 各 AI Profile 對照

給人比較用，AI 平常不必載入。共用核心（C01–C13）對所有 AI 一致；下表只列 Profile 的差異。其他 Profile 的規則僅供參考，不具約束力。

| 主題 | ChatGPT Work（W） | Claude Code（CL） |
| --- | --- | --- |
| 入口 | `AGENTS.md`，預設套用本 Profile | `CLAUDE.md` 以 `@` 引入核心與本 Profile |
| 資源與讀取 | W02–W03：腳本處理重複工作；DOM 斷言、有限失敗摘要 | CL06：大範圍搜尋交給 subagent，只留結論 |
| 測試與證據 | W05：重新產生並查核封存證據 | CL03、CL09：正負驗收路徑；先提交來源再提交證據 |
| 審查 | W06：需獨立審查 | CL08、CL10：依證據審查；subagent 審查只算 AI 審查 |
| PR 與發布 | W06：遵守 C11 | CL04：核對 base／head／疊加依賴，Draft PR |
| 獲授權合併 | W09：expected-head 合併並驗證 | CL13：API 帶入已審查 head SHA 合併並驗證 |
| 受限環境 | — | CL11：被擋下的檢查記為未測 |
| 語言 | W08：英文入口，依要求讀中文 | CL12：以使用者語言回覆 |

新增 AI：建立 `profiles/<id>/`（入口、中文參考、`PROFILE.json`、`VERSION`、`CHANGELOG.md`），選一個未使用的規則前綴，每條規則加上關係標記，登記到 `profiles/REGISTRY.json` 與 `scripts/release_files.json`，並在本表加一欄。

[English ↓](#english)

<a id="english"></a>

# Profile comparison

For human comparison; agents need not load it. The shared core (C01–C13) is identical for every agent; this table lists profile differences only. Other profiles' rules are non-binding references.

| Topic | ChatGPT Work (W) | Claude Code (CL) |
| --- | --- | --- |
| Entry | `AGENTS.md`, this profile by default | `CLAUDE.md` imports core and this profile with `@` |
| Resources and reading | W02–W03: scripts for repeatable work; DOM assertions, bounded failure summaries | CL06: delegate broad searches to subagents, keep conclusions |
| Tests and evidence | W05: regenerate and check sealed evidence | CL03, CL09: positive/negative paths; commit source before evidence |
| Review | W06: independent review required | CL08, CL10: review by evidence; subagent review is AI review only |
| PRs and release | W06: follow C11 | CL04: verify base/head/stacked dependencies, Draft PRs |
| Authorized merge | W09: expected-head merge, then verify | CL13: merge via API with reviewed head SHA, then verify |
| Restricted environments | — | CL11: record blocked checks as untested |
| Language | W08: English entry, Chinese on request | CL12: reply in the user's language |

Adding an agent: create `profiles/<id>/` (entry, Chinese reference, `PROFILE.json`, `VERSION`, `CHANGELOG.md`), choose an unused rule prefix, tag every rule with its relation, register it in `profiles/REGISTRY.json` and `scripts/release_files.json`, and add a column here.

[繁體中文 ↑](#zh-tw)
