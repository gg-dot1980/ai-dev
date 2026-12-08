# Work 測試與證據 v1.1

## [T04] 自動驗收與證據
- [T04.01] 測試前定義門檻：樣本數、通過／失敗、最大延遲、適用的準確率與信賴度、相容性及負向案例。
- [T04.02] 使用確定性 runner，失敗回傳非零 exit code，輸出機器可讀摘要，詳細產物分開保存。包含 Seed、環境、來源 SHA、命令、耗時、計數與失敗原因。測試環境應等同正式環境，但不污染真實使用者資料。
- [T04.03] 合成示例：total=800 passed=800 failed=0 max_ms=172.9 threshold_ms=300；證據=artifacts/test.json。未實際執行且無可追溯產物的摘要不是證明。
- [T04.04] 路由／版本變更時保留有效回歸，測試與產品同步遷移；保留固定、失敗與負向案例。未跑測試不得稱通過。
- [T04.05] 修改本共用工具包時執行 python3 -m unittest discover -s tests -v 及 README 正／負示例並保留結果。負向示例預期 exit 2。以 python3 scripts/refresh_evidence.py 重新產生證據，不得手動編輯 evidence/。文件不代表 CI 已啟用或 gate 已強制執行。

## [T08] 工具包證據驗收

- [T08.01] 經審查的發布清單為 scripts/release_files.json，納入所有批准追蹤檔，Manifest 因自我參照而除外。生成前審查並 stage 新核准檔案。Git checkout 的追蹤清單須等於白名單加 Manifest。不掃描或複製未追蹤檔；拒絕不安全路徑、symlink、常見機密檔名。白名單不等於內容或機密掃描。
- [T08.02] 執行 python3 scripts/refresh_evidence.py。兩個完全相同核准來源的乾淨副本都須通過單元測試（證據尚舊時僅允許暫時跳過 Manifest 測試）、正向示例 exit 0 與損毀示例 exit 2。兩次實際候選 SHA-256 及各自報告的候選摘要須一致。測試期間來源 bytes 不得變動。
- [T08.03] 在隔離副本封存證據、執行包含 Manifest 測試且零跳過的完整測試，保存結果、重新封存再查核，最後驗證根目錄 Manifest。失敗或不完整證據不得通過。
- [T08.04] 執行 python3 scripts/refresh_evidence.py --check 查核已保存證據與確切來源摘要；這是內容一致性檢查，非可信來源證明或重新執行測試。執行 python3 -m scripts.run_tests 取得明確計數。不得手動宣稱通過證據；Draft 可記錄待執行狀態，但 gate 須回非零。先提交來源變更，再另行重新產生並提交證據，使 source_commit 指向受測 commit，且 source_matches_commit 為 true。
- [T08.05] 固定 ID 與英文入口長度為自動結構檢查；翻譯語意需獨立人類或 AI 審查。最終驗收前在乾淨 checkout 驗證確切 Git commit 及證據 bytes。
