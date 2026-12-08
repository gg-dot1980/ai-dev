# ai-dev — 多 AI 開發框架

- [A01] 先讀[必讀共用核心](docs/CORE.zh-TW.md)、適用專案指令及本次授權。AI 預設只讀英文；本文件供繁中參考。
- [A02] 讀取 AGENTS.md 的 AI（ChatGPT Work、Codex）預設使用 [ChatGPT Work Profile](profiles/chatgpt-work/AGENTS.zh-TW.md)；Claude Code 經由根目錄 [CLAUDE.md](CLAUDE.md) 載入 [Claude Code Profile](profiles/claude-code/CLAUDE.zh-TW.md)。使用者在 [profiles/REGISTRY.json](profiles/REGISTRY.json) 明確選擇時才改用其他 Profile。不猜測模型身分或權限。
- [A03] 同時遵守核心、選定 Profile、專案 overlay 及任務範圍。Profile 可提高但不得降低共同標準；衝突須在相關操作前解決。
- [A04] 驗收時讀[測試規範](docs/TESTING.zh-TW.md)，發布前讀[發布規範](docs/RELEASE.zh-TW.md)。其他 Profile 與[研究](research/README.zh-TW.md)只按需查閱。
- [A05] PR-only：AI 僅能在明確授權的任務分支建立準備或更新 PR 所需的 Commit。不得直接推送或更新正式分支、自行合併 PR、刪除分支、改權限、啟用 CI 或部署。由擁有者決定並執行合併，不推定授權。
- [A06] 英文／繁中對應規則同批維護，共用程式與資料保持單一來源。採用專案記錄確切框架 commit 與 Profile 版本。本框架不授予權限，也不是平台強制控制。
