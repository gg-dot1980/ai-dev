[繁體中文](#zh-tw) | [English](#english)

<a id="zh-tw"></a>

# ChatGPT／Codex 初始任務

1. **確認入口**：讀目標專案 main 的 `AGENTS.md`。一般對話、排程與 GitHub 連線不保證自動載入，須實際讀取；讀不到就停下回報。
2. **確認角色與授權**：以提示詞與專案入口為準。未指定就只做唯讀工作並詢問，不因自己是 ChatGPT 就認定負責發布。
3. **查目前狀態**：依專案入口的查法核對正式版本、未結交接與期限，記下來源 commit。
4. **回答五題**：目標、角色、正式版本與來源、下一步、禁止事項。
5. **依角色開始**
   - 發布：核對請求 ID、完整 SHA、前置條件與目前正式版本；一次只發布一版，發布後回讀並回報。
   - 審查：審查指定 head SHA 的差異與測試，不修改作者分支。
   - 研究：獨立取證並標示來源，不為一致而改寫結論。
   - 開發：依 [Work Profile](../profiles/chatgpt-work/AGENTS.zh-TW.md) 在授權分支準備 Draft PR。
6. **結束前**：依 [N11](../docs/COLLABORATION.zh-TW.md) 說明完成到哪一層，只更新自己負責的交接檔並讀回。

排程每次啟動都從第 1 步開始，並在提示詞中寫明入口檔。平台顯示完成不代表成果已保存或發布，須以回讀為準。

[English ↓](#english)

<a id="english"></a>

# ChatGPT / Codex initial tasks

1. **Confirm the entry**: read `AGENTS.md` on the target project's main branch. Plain chats, schedules and GitHub connections are not guaranteed to load it, so read it explicitly; stop and report if it is unreadable.
2. **Confirm role and authorization**: follow the prompt and project entry. Without a role, do read-only work and ask; being ChatGPT does not make you the releaser.
3. **Check the current state**: use the lookup described in the project entry to check the live version, open handoffs and deadlines, and note the source commit.
4. **Answer five questions**: goal, role, live version and source, next step, prohibited actions.
5. **Start by role**
   - Release: verify the request ID, full SHA, prerequisites and live version; release one version at a time, then read back and report.
   - Review: review the diff and tests at the given head SHA without changing the author's branch.
   - Research: gather evidence independently, cite sources and do not rewrite conclusions to agree.
   - Development: follow the [Work profile](../profiles/chatgpt-work/AGENTS.md) and prepare a Draft PR on an authorized branch.
6. **Before finishing**: state the completion level per [N11](../docs/COLLABORATION.en.md), update only the handoff files you own and read them back.

Every scheduled run starts at step 1, and its prompt names the entry file. A platform status of completed does not prove that the result was saved or released; rely on readback.

[繁體中文 ↑](#zh-tw)
