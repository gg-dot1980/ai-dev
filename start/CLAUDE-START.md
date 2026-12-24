[繁體中文](#zh-tw) | [English](#english)

<a id="zh-tw"></a>

# Claude／Claude Code 初始任務

1. **確認入口**：Claude Code 開啟專案後確認 `CLAUDE.md` 及其引入的 `AGENTS.md` 已載入；一般對話與排程須自行取得 repo 並讀取。讀不到就停下回報。
2. **確認角色與授權**：以提示詞與專案入口為準。未指定就只做唯讀工作並詢問。帳號記憶只作線索，與 repo 不符時以 main 及使用者最新指示為準。
3. **查目前狀態**：fetch 最新 main，依專案入口的查法核對正式版本、未結交接與進行中的分支，避免和其他工作階段重複。
4. **回答五題**：目標、角色、正式版本與來源、下一步、禁止事項。
5. **依角色開始**
   - 開發：先跑基線測試，再於授權分支修改；依 [Claude Profile](../profiles/claude-code/CLAUDE.zh-TW.md) 開 Draft PR。
   - 交付：每次只交一個候選；前一筆尚未開始時才可明確取代，不反覆改寫請求。
   - 審查或驗收：核對指定 SHA 與正式環境回讀；被環境擋下的檢查記為未測。
   - 研究：獨立取證並標示來源，不為一致而改寫結論。
6. **結束前**：依 [N11](../docs/COLLABORATION.zh-TW.md) 說明完成到哪一層，推送後讀回，只更新自己負責的交接檔。

不把同一摘要寫進多個檔案；能由 Git 紀錄或測試結果回答的內容，不另寫文件。

[English ↓](#english)

<a id="english"></a>

# Claude / Claude Code initial tasks

1. **Confirm the entry**: after Claude Code opens the project, confirm that `CLAUDE.md` and its imported `AGENTS.md` are loaded; plain chats and schedules must obtain the repository and read them. Stop and report if they are unreadable.
2. **Confirm role and authorization**: follow the prompt and project entry. Without a role, do read-only work and ask. Account memory is only a lead; when it differs from the repository, follow main and the user's latest instruction.
3. **Check the current state**: fetch the latest main and use the lookup described in the project entry to check the live version, open handoffs and active branches, avoiding work already under way in another session.
4. **Answer five questions**: goal, role, live version and source, next step, prohibited actions.
5. **Start by role**
   - Development: run baseline tests before editing on an authorized branch, then open a Draft PR per the [Claude profile](../profiles/claude-code/CLAUDE.md).
   - Handoff: deliver one candidate at a time; supersede explicitly only if the previous one has not started, and do not keep rewriting requests.
   - Review or acceptance: check the given SHA and live readback; record checks blocked by the environment as untested.
   - Research: gather evidence independently, cite sources and do not rewrite conclusions to agree.
6. **Before finishing**: state the completion level per [N11](../docs/COLLABORATION.en.md), read back after pushing and update only the handoff files you own.

Do not write the same summary in several files; do not document what Git history or test results already answer.

[繁體中文 ↑](#zh-tw)
