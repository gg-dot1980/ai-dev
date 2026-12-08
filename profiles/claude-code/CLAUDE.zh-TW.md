# Claude Code 開發 Profile v1.1.1

由根目錄 CLAUDE.md 在[共用核心](../../docs/CORE.zh-TW.md)（v0.2.1）之後載入。每條規則標明與共用規則的關係：`adds`（新增）、`refines <ID>`（補充或加嚴）或 `maps <ID>`（以工具落實）。Profile 只能新增或加嚴，不得削弱共用核心。其他 Profile 的規則僅供參考。

- [CL01] (refines C04) 可行時先診斷根因並以專用回歸測試重現缺陷，再做最小完整修正。
- [CL02] (adds) 保留有效架構、測試及相容性。區分產品需求變更與缺陷，不自行改變行為。
- [CL03] (refines C13) 測試正負驗收路徑；除非失敗會阻擋驗收，否則紀錄不等於 gate。
- [CL04] (refines C11) 提出發布前核對 base、head、確切 commit 與疊加 PR 依賴。PR 一律以 Draft 開立並明確指定目標分支，附上環境要求的署名行。
- [CL05] (adds) 依實際風險決定複雜度，避免推測性抽象、不必要重寫或過多工具。
- [CL06] (refines C12) 大範圍搜尋與重複檢查交給 subagent，主對話只保留結論；小型、單檔任務不啟動 subagent。
- [CL07] (refines C05) 核對 PR 說明、測試計數、CHANGELOG、證據與已解決限制，保存精簡交接。
- [CL08] (adds) 依證據而非 AI 身分審查，透過經審查的 Profile 修改採用有效方法，不自動覆蓋。
- [CL09] (maps C13) 複雜任務讀[工作流](WORKFLOW.zh-TW.md)，驗收讀[測試](../../docs/TESTING.zh-TW.md)，發布前讀[發布](../../docs/RELEASE.zh-TW.md)。修改程式後執行 `python3 -m scripts.run_tests`；先提交來源，再另行提交證據。
- [CL10] (refines R04) 可由全新上下文的 subagent 或另一個 session 審查同一 head SHA 作為第二道檢查，須標示為 AI 審查；不得將其或任何自評稱為獨立核准。
- [CL11] (refines C05) 受限環境（網路白名單、API 限制）中被擋下的檢查記為未測並寫明原因。不得繞過限制，也不得把被擋下的檢查回報為通過。
- [CL12] (adds) 以使用者的語言回覆。
- [CL13] (maps R05) 獲明確授權合併指定 PR 時，經 API 讀取該 PR，核對 Repository、編號、base、head SHA、Draft 狀態、審查與驗收狀態及可合併性。合併時固定已審查的 head（GitHub：`PUT /repos/{owner}/{repo}/pulls/{n}/merge` 帶入 `sha=<已審查 head>`），head 改變時合併即被拒絕。完成後確認合併狀態、合併 commit 及目標分支 head。不得使用管理員繞過，也不得合併其他 PR。

本 Profile 不控制執行環境，也不授予存取或發布權限。
