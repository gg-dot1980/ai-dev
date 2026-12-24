[繁體中文](#zh-tw) | [English](#english)

<a id="zh-tw"></a>

# 專案入口範本

複製到專案根目錄的 `AGENTS.md`，刪除不適用的列。只放長期規則與查法，不放版本號或當日狀態；建議 100 行內。

```markdown
# <專案> 入口

目標：<一句話>。完成的標準：<正式環境達成什麼>。

## 角色
| 角色 | 目前由誰擔任 | 可以做 | 不可以做 |
|---|---|---|---|
| 開發 | | | |
| 審查 | | | |
| 發布 | | | |

## 目前狀態怎麼查
1. 正式版本：<端點或紀錄；沒有就寫不適用>
2. 待發布與未結事項：<既有佇列及最新一筆的位置>
3. 下一步：<檔案與段落>

## 建置與測試
<指令、執行環境、可接受的略過項目>

## 規則
- 交接與發布：<唯一佇列、期限、取代方式>
- 常設授權（C11 例外）：<擁有者原話、日期、範圍、條件、不包含、指明免除的保障；沒有就寫無>
- 禁止：<機密、正式資料、排程、權限、直接推送>

## 規則衝突時
1. 平台限制與安全：不可繞過
2. 擁有者授權：以明確指出的範圍為限
3. 已採用的共用核心：<框架與 commit；沒有就寫無>
4. 專案規則：<專案協定> → 本檔 → 歷史文件

## 初始任務
<各 AI 與使用者的初始任務連結>
```

有 Claude Code 時可另建 `CLAUDE.md`。若 `AGENTS.md` 會選擇其他 AI 的 Profile，改為直接引入核心與 Claude Profile：

```markdown
@AGENTS.md

<只放 Claude 專屬內容；沒有就留空>
```

[English ↓](#english)

<a id="english"></a>

# Project entry template

Copy into the project's root `AGENTS.md` and remove rows that do not apply. Keep only lasting rules and lookup instructions, not version numbers or daily status; aim for under 100 lines.

```markdown
# <Project> entry

Goal: <one sentence>. Done means: <what production achieves>.

## Roles
| Role | Currently held by | May | May not |
|---|---|---|---|
| Development | | | |
| Review | | | |
| Release | | | |

## Finding the current state
1. Live version: <endpoint or record, or not applicable>
2. Pending releases and open items: <the existing queue and where its latest item is>
3. Next step: <file and section>

## Build and test
<commands, runtime, acceptable skips>

## Rules
- Handoff and release: <single queue, deadlines, how to supersede>
- Standing authorization (C11 exception): <owner's words, date, scope, conditions, exclusions, named waivers; or none>
- Prohibited: <secrets, production data, schedules, permissions, direct pushes>

## When rules conflict
1. Platform limits and safety: never bypassed
2. Owner authorization: only within its explicitly stated scope
3. Adopted shared core: <framework and commit, or none>
4. Project rules: <project protocol> → this file → historical documents

## Initial tasks
<links for each AI and the user>
```

With Claude Code, you may also create `CLAUDE.md`. If `AGENTS.md` selects another agent's profile, import the core and Claude profile directly instead:

```markdown
@AGENTS.md

<Claude-specific content only; otherwise leave empty>
```

[繁體中文 ↑](#zh-tw)
