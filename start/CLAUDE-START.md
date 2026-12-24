[繁體中文](#zh-tw) | [English](#english)

<a id="zh-tw"></a>

# Claude／Claude Code 初始任務

1. **確認入口**：Claude Code 開啟專案後，確認原生入口 `CLAUDE.md` 及其引入內容已載入（沒有時為 `AGENTS.md`）；一般對話與排程須自行取得 repo 並讀取。若 checkout 是 PR 候選版本，自動載入的規則可能尚未生效；權限與安全以目標分支上已生效的版本為準。檔案不存在就改讀 README 或既有協定；無法讀取就回報原因。
2. **確認角色與授權**：依提示詞、專案入口或明確的任務內容。能判斷就不追問；不明確時先做唯讀工作。帳號記憶只作線索，與 repo 或使用者最新指示不符時以後者為準。
3. **查目前狀態**：需要修改或交接時 fetch 最新 main，查進行中的分支與未結交接，避免重複；只查任務需要的部分，研究或獨立任務可略過。
4. **依角色開始**
   - 開發：先跑基線測試，再於授權分支修改；依 [Claude Profile](../profiles/claude-code/CLAUDE.zh-TW.md) 開 Draft PR。
   - 交付：每次只交一個候選；前一筆尚未開始時才可明確取代，不反覆改寫請求。
   - 審查或驗收：核對指定 SHA 與正式環境回讀；被環境擋下的檢查記為未測。
   - 研究：獨立取證並標示來源，不為一致而改寫結論。
5. **結束前**：依 [N11](../docs/COLLABORATION.zh-TW.md) 說明完成到哪一層，推送後讀回，只更新自己負責的交接檔。

不把同一摘要寫進多個檔案；能由 Git 紀錄或測試結果回答的內容，不另寫文件。

[English ↓](#english)

<a id="english"></a>

# Claude / Claude Code initial tasks

1. **Confirm the entry**: after Claude Code opens the project, confirm that the native entry `CLAUDE.md` and its imports are loaded (or `AGENTS.md` when there is none); plain chats and schedules must obtain the repository and read it. If the checkout is a PR candidate, automatically loaded rules may not be in effect yet; permissions and safety follow the version in effect on the target branch. If no entry exists, use the README or existing protocol; if it is inaccessible, report why.
2. **Confirm role and authorization**: follow the prompt, project entry or explicit task. Do not ask when the role is clear; otherwise start with read-only work. Account memory is only a lead; when it differs from the repository or the user's latest instruction, follow the latter.
3. **Check the current state**: before changes or handoffs, fetch the latest main and check active branches and open handoffs to avoid duplicate work; check only what the task needs, and skip this for research or standalone tasks.
4. **Start by role**
   - Development: run baseline tests before editing on an authorized branch, then open a Draft PR per the [Claude profile](../profiles/claude-code/CLAUDE.md).
   - Handoff: deliver one candidate at a time; supersede explicitly only if the previous one has not started, and do not keep rewriting requests.
   - Review or acceptance: check the given SHA and live readback; record checks blocked by the environment as untested.
   - Research: gather evidence independently, cite sources and do not rewrite conclusions to agree.
5. **Before finishing**: state the completion level per [N11](../docs/COLLABORATION.en.md), read back after pushing and update only the handoff files you own.

Do not write the same summary in several files; do not document what Git history or test results already answer.

[繁體中文 ↑](#zh-tw)
