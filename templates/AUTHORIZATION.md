[繁體中文](#zh-tw) | [English](#english)

<a id="zh-tw"></a>

# 執行前授權清單（空白模板）

搭配 [PAT-005](../research/AUTHORIZATION.zh-TW.md)。僅在受控儲存區填寫，不保存憑證。使用者授權、平台權限及執行能力分開記錄。

| 欄位 | 值 |
|---|---|
| 任務／Prompt 版本、清單版本、擁有者、執行者／帳號 | TBD |
| 觸發事件、時區、首次執行、預檢提前量、通知方式 | TBD |
| 工具／服務、實際執行環境 | TBD |
| 資源、分支／路徑、資料範圍、可見性 | TBD |
| 禁止操作 | TBD |
| 使用者未回覆時的處理（預設 fail closed） | TBD |
| 整體狀態 DRAFT / AUTH_PENDING / PREFLIGHT / READY / DEGRADED / BLOCKED | TBD |

每個資源 × 操作一列：

| 資源 | 操作 | 必要／選用 | 使用者授權（證據、有效期） | 平台權限 | 執行能力 | 狀態 | 查核時間 | Blocker／負責人／下次查核 |
|---|---|---|---|---|---|---|---|---|
| TBD | read | 必要 | TBD | TBD | 未知 | AUTH_PENDING | TBD | TBD |

狀態值：`APPROVED`、`AUTH_PENDING`、`DENIED`、`UNKNOWN`、`EXPIRED`、`PER_ACTION`（每次都需互動核准）。未知不得標 READY；必要操作未就緒時，DEGRADED 不算成功；授權紀錄不能取代每次事件的現行查核。敏感識別碼與完整錯誤訊息只放受控儲存，公開摘要須去識別。

[English ↓](#english)

<a id="english"></a>

# Preflight authorization manifest (blank template)

For use with [PAT-005](../research/AUTHORIZATION.en.md). Complete only in controlled storage; no credentials. Record user grant, platform permission and runtime capability independently.

| Field | Value |
|---|---|
| Task/prompt version, manifest version, owner, executor/account | TBD |
| Trigger, timezone, first run, preflight lead time, notification path | TBD |
| Tool/service, actual runtime | TBD |
| Resource, branch/path, data scope, visibility | TBD |
| Prohibited actions | TBD |
| Handling when the user does not answer (default fail closed) | TBD |
| Overall status DRAFT / AUTH_PENDING / PREFLIGHT / READY / DEGRADED / BLOCKED | TBD |

One row per resource × operation:

| Resource | Operation | Required/optional | User grant (evidence, validity) | Platform permission | Runtime capability | Status | Checked at | Blocker/owner/next check |
|---|---|---|---|---|---|---|---|---|
| TBD | read | Required | TBD | TBD | Unknown | AUTH_PENDING | TBD | TBD |

Status values: `APPROVED`, `AUTH_PENDING`, `DENIED`, `UNKNOWN`, `EXPIRED`, `PER_ACTION` (interactive approval every time). Unknown is not READY; DEGRADED is not success while a required operation is not ready; historical authorization never replaces live checks at each event. Keep sensitive identifiers and full error messages in controlled storage; de-identify public summaries.

[繁體中文 ↑](#zh-tw)
