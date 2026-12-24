[繁體中文](#zh-tw) | [English](#english)

<a id="zh-tw"></a>

# 使用者初始任務

## 每個專案做一次

1. **決定目標與界線**：新專案填[啟動表](../templates/PROJECT-INTAKE.zh-TW.md)；前五題確認後才開始實作。
2. **指定角色**：誰開發、誰審查、誰發布、誰驗收。同一件工作只有一位主執行者。
3. **建立入口**：請 AI 依[專案入口範本](../templates/PROJECT-ENTRY.md)開 Draft PR，由你審閱後合併。
4. **設定權限**：只給各 AI 完成角色所需的 repo 與平台權限；金鑰直接填在平台設定，不貼進對話或 repo。
5. **更新排程提示詞**：第一步寫明要讀的入口與現況檔。repo 內的提示詞副本不會自動套用到排程。
6. **驗收入口**：建立或修改入口後，用沒有記憶的新對話測試一次，題目見 [N17](../docs/COLLABORATION.zh-TW.md)；不必每次任務都做。

## 每次開始任務

通常只要兩行。角色、驗收與狀態查法由 AI 從專案入口及既有授權判斷：

```text
專案：<owner/repo>
任務：<一句話>
```

一般對話或排程不會自動讀檔時，加一行「先讀 AGENTS.md」。只有會改變結果時才補充：指定角色、特殊驗收條件，或新的外部操作授權。新專案或缺少重大決定時才填完整啟動表。

## 只有你能決定

合併與發布授權、公開或私人、權限與金鑰、付費、重大產品取捨，以及兩個 AI 意見不同時採用哪一案。

不想逐一核准時，可以給限定範圍的常設授權（C11 例外）。它只省去逐一核准；測試、獨立審查等保障仍會執行，除非你逐項指明免除。範圍與條件要寫清楚，沒寫到的仍依預設規則：

```text
在 <owner/repo>，<角色> 可以在 <條件，例如必要測試全過> 時 <動作，例如合併 PR>，不必每次問我。
不包含：<例如部署、權限、其他 repo>。
免除的保障：<例如獨立審查；沒有就寫無>。有效到我撤回為止。
```

請 AI 把原話、日期與範圍記在該專案。

[English ↓](#english)

<a id="english"></a>

# User initial tasks

## Once per project

1. **Set the goal and limits**: for a new project, fill in the [kickoff form](../templates/PROJECT-INTAKE.en.md); implementation starts after the first five answers are confirmed.
2. **Assign roles**: who develops, reviews, releases and accepts. Each piece of work has one primary executor.
3. **Create the entry**: ask an AI to open a Draft PR from the [project entry template](../templates/PROJECT-ENTRY.md); review and merge it yourself.
4. **Set permissions**: give each AI only the repository and platform access its role needs. Enter keys directly in platform settings, never in chat or the repository.
5. **Update schedule prompts**: make reading the entry and state files the first step. Prompt copies in a repository are not applied to schedules automatically.
6. **Accept the entry**: after creating or changing it, test once in a new conversation without memory using the questions in [N17](../docs/COLLABORATION.en.md); this is not needed for every task.

## At the start of each task

Two lines are usually enough. The AI infers its role, acceptance and state lookup from the project entry and existing authorization:

```text
Project: <owner/repo>
Task: <one sentence>
```

For plain chats or schedules that do not load files, add "Read AGENTS.md first." Add more only when it changes the result: a specific role, special acceptance criteria or a new authorization for external actions. Fill in the full kickoff form only for new projects or missing major decisions.

## Decisions only you make

Merge and release authorization, public or private visibility, permissions and keys, spending, major product trade-offs, and which option to take when two AIs disagree.

To avoid approving each item, you may give a standing authorization with a stated scope (the C11 exception). It only removes repeated approval; tests, independent review and other safeguards still run unless you name a waiver. State the scope and conditions; anything unstated follows the default rules:

```text
In <owner/repo>, <role> may <action, e.g. merge PRs> when <condition, e.g. all required tests pass> without asking me each time.
Not included: <e.g. deployment, permissions, other repositories>.
Waived safeguards: <e.g. independent review; or none>. Valid until I revoke it.
```

Ask the AI to record your words, the date and the scope in that project.

[繁體中文 ↑](#zh-tw)
