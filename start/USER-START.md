[繁體中文](#zh-tw) | [English](#english)

<a id="zh-tw"></a>

# 使用者初始任務

## 每個專案做一次

1. **決定目標與界線**：填[啟動表](../templates/PROJECT-INTAKE.zh-TW.md)；前五題確認後才開始實作。
2. **指定角色**：誰開發、誰審查、誰發布、誰驗收。同一件工作只有一位主執行者。
3. **建立入口**：請 AI 依[專案入口範本](../templates/PROJECT-ENTRY.md)開 Draft PR，由你審閱後合併。
4. **設定權限**：只給各 AI 完成角色所需的 repo 與平台權限；金鑰直接填在平台設定，不貼進對話或 repo。
5. **更新排程提示詞**：第一步寫明要讀的入口與現況檔。repo 內的提示詞副本不會自動套用到排程。
6. **驗收入口**：開沒有記憶的新對話，貼上下方開場，核對五題回答。

## 每次開始任務

貼上這段並填空：

```text
專案：<owner/repo>
先讀 main 的 AGENTS.md，再依它的說明查目前狀態。
你的角色：<開發／審查／發布／研究>
本次任務：<一句話>
完成條件：<要到哪一層：產出／測試／合併／發布／回讀／驗收>
已授權：<可做的外部操作；沒有就寫無>
開始前先回答：專案目標、你的角色、正式版本與查證來源、下一步、禁止事項。
讀不到檔案就停下告訴我，不要猜。
```

## 只有你能決定

合併與發布授權、公開或私人、權限與金鑰、付費、重大產品取捨，以及兩個 AI 意見不同時採用哪一案。

不想逐一核准時，可以給限定範圍的常設授權（C11 例外）。範圍與條件要寫清楚，沒寫到的仍依預設規則：

```text
在 <owner/repo>，<角色> 可以在 <條件，例如必要測試全過> 時 <動作，例如合併 PR>，不必每次問我。
不包含：<例如部署、權限、其他 repo>。有效到我撤回為止。
```

請 AI 把原話、日期與範圍記在該專案。

[English ↓](#english)

<a id="english"></a>

# User initial tasks

## Once per project

1. **Set the goal and limits**: fill in the [kickoff form](../templates/PROJECT-INTAKE.en.md); implementation starts after the first five answers are confirmed.
2. **Assign roles**: who develops, reviews, releases and accepts. Each piece of work has one primary executor.
3. **Create the entry**: ask an AI to open a Draft PR from the [project entry template](../templates/PROJECT-ENTRY.md); review and merge it yourself.
4. **Set permissions**: give each AI only the repository and platform access its role needs. Enter keys directly in platform settings, never in chat or the repository.
5. **Update schedule prompts**: make reading the entry and state files the first step. Prompt copies in a repository are not applied to schedules automatically.
6. **Accept the entry**: open a new conversation without memory, paste the opening below and check the five answers.

## At the start of each task

Paste and complete:

```text
Project: <owner/repo>
Read AGENTS.md on main first, then look up the current state as it describes.
Your role: <development / review / release / research>
Task: <one sentence>
Done when: <level: produced / tested / merged / released / read back / accepted>
Authorized: <external actions allowed; write none if there are none>
Before starting, answer: project goal, your role, live version and where you verified it, next step, prohibited actions.
If you cannot read a file, stop and tell me. Do not guess.
```

## Decisions only you make

Merge and release authorization, public or private visibility, permissions and keys, spending, major product trade-offs, and which option to take when two AIs disagree.

To avoid approving each item, you may give a standing authorization with a stated scope (the C11 exception). State the scope and conditions; anything unstated follows the default rules:

```text
In <owner/repo>, <role> may <action, e.g. merge PRs> when <condition, e.g. all required tests pass> without asking me each time.
Not included: <e.g. deployment, permissions, other repositories>. Valid until I revoke it.
```

Ask the AI to record your words, the date and the scope in that project.

[繁體中文 ↑](#zh-tw)
