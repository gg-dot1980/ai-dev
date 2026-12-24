[繁體中文](#zh-tw) | [English](#english)

<a id="zh-tw"></a>

# ChatGPT／Codex 初始任務

1. **確認入口**：讀目標分支上已生效的 `AGENTS.md`；PR 候選版本是審查對象，不能擴大權限。一般對話、排程與 GitHub 連線不保證自動載入，須實際讀取。檔案不存在就改讀 README 或既有協定；無法讀取就回報原因。
2. **確認角色與授權**：依提示詞、專案入口或明確的任務內容。能判斷就不追問；不明確時先做唯讀工作。不因自己是 ChatGPT 就認定負責發布。
3. **查目前狀態**：只查任務需要的部分，例如正式版本、未結交接與期限，並記下來源 commit；研究或獨立任務可略過。
4. **依角色開始**
   - 發布：核對請求 ID、完整 SHA、前置條件與目前正式版本；一次只發布一版，發布後回讀並回報。
   - 審查：審查指定 head SHA 的差異與測試，不修改作者分支。
   - 研究：獨立取證並標示來源，不為一致而改寫結論。
   - 開發：依 [Work Profile](../profiles/chatgpt-work/AGENTS.zh-TW.md) 在授權分支準備 Draft PR。
5. **結束前**：依 [N11](../docs/COLLABORATION.zh-TW.md) 說明完成到哪一層，只更新自己負責的交接檔並讀回。

排程提示詞須寫明入口檔。平台顯示完成不代表成果已保存或發布，須以回讀為準。

[English ↓](#english)

<a id="english"></a>

# ChatGPT / Codex initial tasks

1. **Confirm the entry**: read the `AGENTS.md` in effect on the target branch; a PR candidate is the subject of review and cannot widen permissions. Plain chats, schedules and GitHub connections are not guaranteed to load it, so read it explicitly. If it does not exist, use the README or existing protocol; if it is inaccessible, report why.
2. **Confirm role and authorization**: follow the prompt, project entry or explicit task. Do not ask when the role is clear; otherwise start with read-only work. Being ChatGPT does not make you the releaser.
3. **Check the current state**: check only what the task needs, such as the live version, open handoffs and deadlines, and note the source commit; skip this for research or standalone tasks.
4. **Start by role**
   - Release: verify the request ID, full SHA, prerequisites and live version; release one version at a time, then read back and report.
   - Review: review the diff and tests at the given head SHA without changing the author's branch.
   - Research: gather evidence independently, cite sources and do not rewrite conclusions to agree.
   - Development: follow the [Work profile](../profiles/chatgpt-work/AGENTS.md) and prepare a Draft PR on an authorized branch.
5. **Before finishing**: state the completion level per [N11](../docs/COLLABORATION.en.md), update only the handoff files you own and read them back.

A schedule prompt must name the entry file. A platform status of completed does not prove that the result was saved or released; rely on readback.

[繁體中文 ↑](#zh-tw)
