[繁體中文](#zh-tw) | [English](#english)

<a id="zh-tw"></a>

# 執行前授權清單（空白模板）

選用模板；各 AI 可自行調整或不用。僅在受控儲存區填寫，不保存憑證。使用者授權、平台權限及執行能力分開記錄。

| 欄位 | 值 |
|---|---|
| 任務／Prompt 版本、擁有者、執行者／帳號 | TBD |
| 觸發事件、時區、首次執行、查核提前量 | TBD |
| 工具／服務、實際執行環境 | TBD |
| 資源、分支／路徑、資料範圍、可見性 | TBD |
| 必要／選用操作、禁止操作、副作用 | TBD |
| 使用者授權證據、有效期、撤銷條件 | TBD |
| 平台實際權限及逐項核准限制 | TBD |
| Preflight 環境、時間、方法、結果、證據 | TBD |
| 狀態 READY / DEGRADED / BLOCKED 等 | TBD |
| Blocker、受影響操作、使用者設定、下一步 | TBD |

每個資源×操作可分列下表（欄位為參考，非強制介面）。

| 資源／操作 | 必要性／依賴 | 使用者授權／證據 | 平台權限／證據 | 環境能力／證據 | 檢查時間／有效期 | Blocker／負責人／期限／下一步 |
|---|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD | TBD |

未知不得標 READY；授權紀錄不能取代現行查核。

[English ↓](#english)

<a id="english"></a>

# Preflight authorization manifest (blank template)

Optional template; each AI may adapt or omit it. Complete only in controlled storage; no credentials. Record user grant, platform permission and runtime capability independently.

| Field | Value |
|---|---|
| Task/prompt version, owner, executor/account | TBD |
| Trigger, timezone, first run, preflight lead time | TBD |
| Tool/service, actual runtime | TBD |
| Resource, branch/path, data scope, visibility | TBD |
| Required/optional and prohibited actions, side effects | TBD |
| User authorization evidence, validity, revocation | TBD |
| Effective platform permissions and per-action approvals | TBD |
| Preflight environment, time, method, result, evidence | TBD |
| Status READY / DEGRADED / BLOCKED etc. | TBD |
| Blocker, affected operation, user configuration, next step | TBD |

An illustrative per-resource × action matrix (not a mandatory interface):

| Resource/action | Required/dependencies | User grant/evidence | Platform permission/evidence | Runtime capability/evidence | Checked/expiry | Blocker/owner/due/next step |
|---|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD | TBD |

Unknown is not READY; historical authorization never replaces live checks.

[繁體中文 ↑](#zh-tw)

