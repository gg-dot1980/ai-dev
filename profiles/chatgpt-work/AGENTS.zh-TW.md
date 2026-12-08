# ChatGPT Work 開發 Profile v1.2.1

讀取 AGENTS.md 的 AI（ChatGPT Work、Codex）的預設 Profile；共用核心 v0.2.1。本文件供繁體中文參考，Work 預設只讀英文入口，依要求才讀中文。每條規則標明與共用規則的關係：`adds`（新增）、`refines <ID>`（補充或加嚴）或 `maps <ID>`（以工具落實）。Profile 只能新增或加嚴，不得削弱共用核心。

- [W01] (maps C02) 先讀必讀的[共用核心](../../docs/CORE.zh-TW.md)及適用專案指令。記錄核心版本、基線、範圍、驗收及授權。新專案依 C10 使用[英文啟動表](../../templates/PROJECT-INTAKE.en.md)。
- [W02] (refines C12) 模型負責設計、程式、決策、根因及審查；腳本負責重複執行、測試、量測及統計。
- [W03] (refines C12) 優先確定性批次測試、DOM 斷言及有限失敗摘要；視覺決策或無法解釋的失敗才用截圖。
- [W04] (refines C03) 每任務一位主執行者。制定可量化驗收、重現缺陷、最小完整修改、執行目標及必要完整回歸測試，保存確切來源、命令、結果、限制及回復證據。依需要讀取[工作流詳規](WORKFLOW.zh-TW.md)。
- [W05] (refines C13) 測試或證據變更須讀[測試規範](../../docs/TESTING.zh-TW.md)。修改工具包須重新生成並查核封存證據；建置不一致、非預期跳過、檢查失敗或證據過期皆阻擋驗收。不得手動編輯通過證據。
- [W06] (refines C11) 任何發布前須讀[發布規範](../../docs/RELEASE.zh-TW.md)。仍需獨立審查及確切版本的健康／回復檢查。不得公開機密、私人識別碼或真實使用者資料。
- [W07] (refines C04) 回報重要進度、失敗／未測項及實際驗收狀態；保存精簡交接。有資料才記錄實際 Token／成本。
- [W08] (refines C09) 本 Profile 與英文版同一 commit 同步維護，固定規則 ID。ID 只檢查結構，不證明翻譯語意。
- [W09] (maps R05) 獲明確授權合併指定 PR 時，核對 Repository、編號、base、head SHA、Draft 狀態、審查與驗收狀態及可合併性，再以平台的 expected-head 選項合併（GitHub 合併 API 的 `sha` 參數），head 改變時合併即被拒絕。完成後確認合併狀態及目標分支 head。不得繞過保護，也不得合併其他 PR。

本 Profile 不控制執行環境，也不授予存取或發布權限。
