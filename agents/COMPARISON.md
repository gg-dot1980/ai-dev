[繁體中文](#zh-tw) | [English](#english)

<a id="zh-tw"></a>

# 各 AI 指引對照

給人比較用，AI 平常不必載入。共用核心（C01–C10）對所有 AI 一致；下表只列 overlay 的差異。別的 AI 的規則僅供參考，不具約束力。

| 主題 | ChatGPT（W） | Claude（K） |
| --- | --- | --- |
| 入口 | `AGENTS.md` 指向核心與 overlay | `CLAUDE.md` 以 `@` 引入核心與 overlay |
| 讀取與資源 | W03：只讀相關檔案，確定性批次測試 | K04：大範圍搜尋交給 subagent，只留結論 |
| 測試與證據 | W05：重新產生並查核封存證據 | K03：run_tests、refresh、--check；先提交來源再提交證據 |
| 審查 | W06：需獨立審查 | K05：subagent／另一 session 可做 AI 審查，不等於獨立核准 |
| 授權 | W06：未授權不推送、合併、部署 | K02：先詢問；可用權限 deny 規則強制 |
| 受限環境 | — | K07：被擋下的檢查記為未測 |
| 語言 | W08：英文入口，依要求讀中文 | K08：以使用者語言回覆 |

新增 AI：在 `agents/<名稱>/` 建立 `OVERLAY.en.md`／`OVERLAY.zh-TW.md`，選一個未使用的規則前綴，登記到 `agents/REGISTRY.json` 與 `scripts/release_files.json`，新增入口檔，並在本表加一欄。測試會依 registry 自動檢查。

[English ↓](#english)

<a id="english"></a>

# Agent guidance comparison

For human comparison; agents need not load it. The shared core (C01–C10) is identical for every agent; this table lists overlay differences only. Other agents' rules are non-binding references.

| Topic | ChatGPT (W) | Claude (K) |
| --- | --- | --- |
| Entry | `AGENTS.md` points to core and overlay | `CLAUDE.md` imports core and overlay with `@` |
| Reading and resources | W03: relevant files only, deterministic batch tests | K04: delegate broad searches to subagents, keep conclusions |
| Tests and evidence | W05: regenerate and check sealed evidence | K03: run_tests, refresh, --check; commit source before evidence |
| Review | W06: independent review required | K05: subagent/separate session as AI review, not independent approval |
| Authorization | W06: no push, merge or deploy without authorization | K02: ask first; permission deny rules may enforce |
| Restricted environments | — | K07: record blocked checks as untested |
| Language | W08: English entry, Chinese on request | K08: reply in the user's language |

Adding an agent: create `agents/<name>/OVERLAY.en.md` and `OVERLAY.zh-TW.md`, choose an unused rule prefix, register it in `agents/REGISTRY.json` and `scripts/release_files.json`, add its entry file and add a column here. Tests check the registry automatically.

[繁體中文 ↑](#zh-tw)
