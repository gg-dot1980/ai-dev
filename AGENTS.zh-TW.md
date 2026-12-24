# ai-dev — 多 AI 開發框架

- [A01] 先讀[必讀共用核心](docs/CORE.zh-TW.md)、適用專案指令及本次授權。AI 預設只讀英文；本文件供繁中參考。
- [A02] 讀取 AGENTS.md 的 AI（ChatGPT Work、Codex）預設使用 [ChatGPT Work Profile](profiles/chatgpt-work/AGENTS.zh-TW.md)；Claude Code 經由根目錄 [CLAUDE.md](CLAUDE.md) 載入 [Claude Code Profile](profiles/claude-code/CLAUDE.zh-TW.md)。由提示詞指定讀取本檔的一般對話或排程，依執行環境載明的產品選用：ChatGPT 用 Work Profile；Claude 用 Claude Code Profile，並直接讀取該 Profile 與核心。產品不明或沒有對應 Profile 時只遵守共用核心。Profile 只決定適用規則，不代表具備工具、存取或寫入權限；依實際可用能力執行，只停止受影響的操作。排程須在自己的指示中寫明入口，repo 內的提示詞副本不會更新排程。使用者在 [profiles/REGISTRY.json](profiles/REGISTRY.json) 明確選擇時才改用其他 Profile。不猜測模型身分或權限。
- [A03] 同時遵守核心、選定 Profile、專案 overlay 及任務範圍。Profile 可提高但不得降低共同標準；衝突須在相關操作前解決。
- [A04] 驗收時讀[測試規範](docs/TESTING.zh-TW.md)，發布前讀[發布規範](docs/RELEASE.zh-TW.md)。其他 Profile 與[研究](research/README.zh-TW.md)只按需查閱。
- [A05] PR-only：僅在明確授權的任務分支提交 Draft PR 所需 Commit。不得直接推送或更新正式分支、force-push 或刪除分支。擁有者可親自合併，或依 C11、R05 於必要驗證及獨立審查後明確授權 AI 合併指定 PR。不推定授權；其他外部操作須另行授權。例外：C11 的擁有者限定範圍授權只取代逐一 PR 核准；除非擁有者指明免除，其他保障維持不變。
- [A06] 英文／繁中對應規則同批維護，共用程式與資料保持單一來源。採用專案記錄確切框架 commit 與 Profile 版本。本框架不授予權限，也不是平台強制控制。
- [A07] 任務涉及入口、角色、交接或發布時讀[協作規範](docs/COLLABORATION.zh-TW.md)；它適用於所有 AI，不得削弱核心。[start/](start/README.md) 是給無記憶對話的選用上手說明。
