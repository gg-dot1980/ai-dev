# Claude overlay v1.0

適用於讀取 CLAUDE.md 的 Claude Code；CLAUDE.md 會引入共用核心與本檔。每條規則標明與共用規則的關係：`adds`（新增）、`refines <ID>`（補充或加嚴）或 `maps <ID>`（以工具落實共用規則）。overlay 只能新增或加嚴，不得削弱共用核心。引用其他 AI 的規則（如「參考 W03」）僅供參考，不具約束力。

- [K01] (maps C02) CLAUDE.md 引入共用核心與本 overlay。任務需要時才讀 docs/core 詳規；比較各 AI 時才讀 agents/COMPARISON.md。新專案依 C10 使用 templates/PROJECT-INTAKE.en.md。
- [K02] (maps C07) 推送、合併、建立 PR、CI、排程、權限或部署前須先詢問，除非使用者當次要求已授權。採用專案可用 Claude Code 權限 deny 規則強制執行；僅有文件規則不等於平台控制。
- [K03] (refines C08) 修改程式後執行 `python3 -m scripts.run_tests`。修改工具包另須執行 `python3 scripts/refresh_evidence.py` 及 `--check`；先提交來源，再以獨立 commit 提交證據（T08.04）。
- [K04] (adds) 大範圍搜尋與重複檢查交給 subagent，主對話只保留結論。小型、單檔任務不啟動 subagent。資源原則同 W03（參考）。
- [K05] (refines R04) 可由全新上下文的 subagent 或另一個 session 審查同一 head SHA 作為第二道檢查，須標示為 AI 審查，不等於獨立核准。
- [K06] (refines R02) 在任務分支工作，PR 一律以 Draft 開立並明確指定目標分支。commit 與 PR 說明附上環境要求的署名行。
- [K07] (refines C05) 受限環境（網路白名單、API 限制）中被擋下的檢查記為未測並寫明原因。不得繞過限制，也不得把被擋下的檢查回報為通過。
- [K08] (refines C09) 本 overlay 與英文版同一 commit 同步維護，固定規則 ID。以使用者的語言回覆。

本 overlay 不控制執行環境，也不授予存取或發布權限。
