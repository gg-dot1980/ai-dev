[繁體中文](#zh-tw) | [English](#english)

<a id="zh-tw"></a>

# 變更紀錄

## 未發布 — 冷啟動實測後的入口修正

- A02 補上由提示詞指定讀取 `AGENTS.md` 的一般對話與排程該用哪個 Profile；產品不明時只遵守共用核心；並註明 Profile 不代表工具或權限、排程須在自己的指示中寫明入口。
- README 移除合併後已過時的「尚待合併」「尚未核准」文字，改為不隨 PR 狀態變動的說明；合併授權摘要補上 C11 例外。核心與 Profile 規則不變。

## 未發布 — 共用入口、協作規範與初始任務

- 新增 `docs/COLLABORATION.zh-TW.md` 與英文對應檔（N01–N18）：無記憶入口、角色、交接、發布、完成層級、證據與入口驗收。補充核心，各 Profile 規則不變。
- 核心 v0.2.2：C11 新增擁有者限定範圍授權例外，明確指出範圍與授權時不必逐一 PR 核准；其他保障除非逐項指明免除，否則維持；A05、R05、N16 同步，使用者初始任務附授權寫法。Claude Profile 1.1.2、Work Profile 1.2.2 只更新核心版本。
- 依 ChatGPT 對 `a7637e9`、`c441db6` 的審查修訂 N01、N03–N05、N08–N10、N16–N18：保留原生入口、未合併內容不得擴權、區分不存在與無法讀取、五題僅用於冷啟動驗收、四層權限順序；使用者開場縮為兩行，`start/` 改為選用。
- 新增 `start/`：使用者、ChatGPT／Codex、Claude／Claude Code 各自的初始任務；新增 `templates/PROJECT-ENTRY.md` 供其他專案建立入口。
- `AGENTS.md` 新增 A07，`CLAUDE.md`、README 加入導覽；中英規則 ID 測試納入新規範，發布白名單加入新檔並重新產生證據。

## 未發布 — 執行前授權查核（PAT-005）

- 新增 `research/AUTHORIZATION.zh-TW.md` 與英文對應檔（PAT-005）及選用模板 `templates/AUTHORIZATION.md`：使用者授權、平台權限、執行能力分開查核，就緒狀態，每次事件重新驗證，與 PAT-004 的權限邊界。各 AI 自行選擇實作或不採用；不修改核心或 Profile、不啟用排程。
- 跨 Profile 學習頁與 README 登記 PAT-005；發布白名單加入新檔並重新產生證據。

## 未發布 — 記憶重整研究參考

- 新增 `research/MEMORY-CONSOLIDATION.zh-TW.md` 與英文對應檔（PAT-004）：記憶分層、重整操作、觸發時機、合成參考實作草圖、驗證案例與限制；併入 PR #7 的受控儲存配置、來源與狀態欄位（candidate／verified／superseded／rejected）、增量處理流程、權限與安全，以及有無重整的比較評估設計；依 ChatGPT 交叉審查改為 LLM 只提案、確定性 policy gate 核准，交易式 checkpoint，受保護的衰減（修正零存取紀錄分數為 0），依來源分類，並新增穩健性負案例；第二輪審查後改為 journal 式處理（已存計畫重播、回讀後以 compare-and-set 推進 checkpoint）、冪等鍵加入 `operation_id`、policy 判定分為 APPROVED／REJECTED／DEFERRED／CONFLICT／DUPLICATE、schema 加入 `source_kind`（取自可信 metadata），並定義候選升格與過期；第三輪審查後補上 CAS 後中斷的恢復、先固定快照再檢索、套用前重新查核授權與 tombstone、延後與衝突的收尾流程，以及 `source_kind` 一律以 metadata 覆寫。僅為選讀參考，未由任何 Profile 採用；核心、Profile 規則與程式行為不變。
- 跨 Profile 學習頁登記 PAT-004；發布白名單加入兩個新檔並重新產生證據。

## 0.2.1 — 明確授權合併

- C11、A05、R01、R05 及各 Profile 同步：擁有者可明確授權 AI 合併指定 PR；須核對確切候選、驗收、獨立審查及平台保護。禁止直接推送正式分支、force-push、刪除分支及推定授權的規則不變。
- 核心版本升至 0.2.1，Work 1.2.1、Claude 1.1.1。新候選證據須重新生成；先前 33 項通過僅適用舊候選。

## 0.2.0 — 整合 PR #4 與 PR #5

- 以 PR #5 的 profiles／PR-only 結構為基礎，整合 PR #4 的做法：根目錄新增 `CLAUDE.md`，以 `@` 自動引入核心與 Claude Profile；新增 `profiles/COMPARISON.md`。
- `AGENTS.md` 讀者（ChatGPT Work、Codex）預設套用 chatgpt-work Profile。
- 每條 Profile 規則標記 `adds`／`refines <ID>`／`maps <ID>`，並以測試檢查引用的共用規則存在；刪除與 C12 重複的文字。Claude Profile 1.1.0 新增 CL10–CL12。
- 核心 v0.2.0：C11 註明細化 C07；核心版本與工具包 VERSION 脫鉤；`CORE-SOURCE.json` 固定核心規則正規化摘要，恢復離線防偏離測試。
- 修正 chatgpt-work 中文 Profile 失效連結；所有 Markdown 相對連結經檢查。

## 0.1.5 — 多 AI 框架候選

- 共用核心單一來源、獨立 Work 1.1.1 與 Claude 1.0.0 Profile、語言分檔、Registry 與跨 AI 學習。
- 所有 AI 採 PR-only，禁止直接推送正式分支及自行合併；僅獲授權任務分支準備 Draft PR，擁有者合併。
- 保留既有驗收程式與測試，調整 Profile 結構測試及發布清單；新候選證據待執行，未宣稱通過。

## 0.1.4 — 2026-12-08 (Work 分支候選)

- 雙次候選摘要一致、預期測試計數、零跳過完整測試與封存證據改為強制 gate；新增 --check 及結構化計數。
- 使用明確發布白名單與 Git 追蹤清單核對，拒絕不安全路徑、symlink 及未批准檔案；不掃描未追蹤資料。
- 證據新增 source_commit 與 source_matches_commit（資訊性來源追溯）；CORE-SOURCE.json 固定兩語核心規則正規化摘要，並以離線測試核對快照未偏離上游；README 區分 Work 分支版本與固定共用核心版本；提交於確切候選重跑產生的通過證據。
- Work overlay v1.1：精簡英文入口、固定上游核心、依需要讀工作流／測試／發布文件；中英文 Rule ID 結構測試不等於語意審查。
- 本機隔離程式／合成文件測試 28/28 通過；該 Work 候選後由 PR #3 補足完整 checkout 驗證。禁止以待執行資料當作通過證據。未合併、未部署、未設定 CI。

## 0.1.3 — 2026-12-08

- 修正：`verify()` 遇到非物件 JSON（如 `[1]`、`null`）原本拋出 `AttributeError`，現改為 `ValueError`，維持 fail-closed 例外型別。
- 修正：`run_example.py` 不再以 `assert` 判斷結果，`python -O` 下仍會檢查基線與回復。
- 新增 `scripts/refresh_evidence.py`，於兩個乾淨副本實際執行測試與正負示例後重新產生 `evidence/validation.json` 與 `evidence/manifest.json`；`project_specific_content_hits` 因無可重跑的檢查方法而移除。
- 新增 `tests/test_hardening.py`：非物件 JSON、無效 JSON、錯誤摘要格式、示例 exit code（含 `-O`）、manifest 與檔案一致、中英 overlay 章節與條列數一致。
- 補登 chatgpt-work overlay v1.0（41c79cc）：該 commit 新增 `AGENTS.zh-TW.md` 並改寫 `AGENTS.md`／`README.md`，但未更新證據；本版重新產生。
- 測試由 9 增至 17；未實際部署、未設定外部 CI、未經獨立審查。

## 0.1.2 — 2026-11-19

- 新增繁中與英文空白啟動表，兩語 README 均提供入口；八個欄位對等，不預填使用者資料。僅表格採分語言例外，未改程式或權限。
- AI 啟動新專案必須呈現八題並詢問缺漏，確認前五題後才可視計畫為議定，其餘於相關操作前確認。
- 重跑固定測試與正負案例，更新證據及摘要。

## 0.1.1 — 2026-11-19

- 將流程文件改為專案中立的通用指引，同步雙語規則及 PR 檢查表。
- 程式行為未變；重跑固定測試、正負案例並更新證據及檔案摘要。

## 0.1.0 — 2026-11-19

- 初始公開 POC：工作流規格、AGENTS、PR／review／交接模板與 Sites adapter 指引。
- 純 Python 合成產物、SHA-256、fail-closed 模擬部署／健康／回復。
- 9 個固定測試、兩個乾淨目錄驗證、確定性建置及損毀負案例。
- 無實際部署設定、無外部 CI 配置、無獨立強制 review／merge gate；不是應用程式或 production 驗收。

- 文件 patch：每份 Markdown 同頁完整中英文與語言導覽，程式與 JSON 維持單一來源；程式行為與驗收門檻未變，重跑測試並同步證據。

## Patch 規則

每次 patch 記錄目的、真實程式改動、版本、測試命令、通過／失敗／未測、產物摘要與限制，並同步 evidence 與交接。不可只改版本號或 release note 冒充功能進度。

[English ↓](#english)

<a id="english"></a>

# Changelog

## Unreleased — entry fixes after a cold-start test

- A02 states which profile applies to plain chats and schedules told to read `AGENTS.md`; when the product is unknown, only the shared core applies. It also notes that a profile implies no tools or permissions and that schedules must name their entry in their own instructions.
- README drops the pending-merge and not-approved wording that became outdated after merging, replacing it with text that does not depend on PR status, and its merge summary now mentions the C11 exception. Core and profile rules are unchanged.

## Unreleased — shared entry, collaboration guide and initial tasks

- Add `docs/COLLABORATION.en.md` and its Traditional Chinese counterpart (N01–N18): memory-free entry, roles, handoff, release, completion levels, evidence and entry acceptance. Supplements the core; profile rules are unchanged.
- Core v0.2.2: C11 gains an exception for owner authorizations with an explicitly stated scope, which need no per-PR approval; other safeguards remain unless a waiver is named; A05, R05 and N16 follow, and the user initial tasks show how to write one. Claude profile 1.1.2 and Work profile 1.2.2 update only the core version.
- Revise N01, N03–N05, N08–N10 and N16–N18 after ChatGPT's reviews of `a7637e9` and `c441db6`: keep native entries, prevent unmerged content from widening permissions, distinguish absent from inaccessible, use the five questions only for cold-start acceptance and define four authority layers; the user opening shrinks to two lines and `start/` becomes optional.
- Add `start/` with separate initial tasks for the user, ChatGPT / Codex and Claude / Claude Code; add `templates/PROJECT-ENTRY.md` for creating entries in other projects.
- Add A07 to `AGENTS.md` and navigation to `CLAUDE.md` and README; include the new guide in the paired rule-ID test, add the files to the release inventory and regenerate evidence.

## Unreleased — preflight authorization (PAT-005)

- Add `research/AUTHORIZATION.en.md` and its Traditional Chinese counterpart (PAT-005) plus the optional template `templates/AUTHORIZATION.md`: separate checks of user grant, platform permission and runtime capability, readiness states, revalidation at every event and the authority boundary with PAT-004. Each agent chooses its own implementation or declines adoption; no core/profile changes or scheduler activation.
- Register PAT-005 in cross-profile learning and README; add the files to the release inventory and regenerate evidence.

## Unreleased — memory consolidation research reference

- Add `research/MEMORY-CONSOLIDATION.en.md` and its Traditional Chinese counterpart (PAT-004): memory layers, consolidation operations, triggers, a synthetic reference sketch, validation cases and limitations; incorporates PR #7's controlled-storage layout, provenance and status fields (candidate/verified/superseded/rejected), incremental pipeline, authorization and safety, and with/without-consolidation evaluation design; after ChatGPT cross-review, the LLM only proposes and a deterministic policy gate approves, checkpoints are transactional, decay is protected (fixing a zero score for never-accessed records), sources are tagged, and robustness negative cases are added; after the second review, processing is journal-based (stored-plan replay, compare-and-set checkpoint after readback), idempotency keys include `operation_id`, policy decisions are APPROVED/REJECTED/DEFERRED/CONFLICT/DUPLICATE, the schema adds `source_kind` from trusted metadata, and candidate promotion and expiry are defined; after the third review, recovery after a landed compare-and-set, snapshot-first retrieval, rechecking authority and tombstones before apply, deferred/conflict lifecycles and metadata-only `source_kind` are specified. Optional reference only, adopted by no profile; core, profile rules and code behavior are unchanged.
- Register PAT-004 in cross-profile learning; add both files to the release inventory and regenerate evidence.

## 0.2.1 — Explicitly authorized PR merges

- Synchronize C11, A05, R01, R05 and profiles: the owner may explicitly authorize AI to merge a specific PR after exact-candidate, acceptance, independent-review and platform checks. Direct formal-branch pushes, force-pushes, branch deletions and implied authorization remain prohibited.
- Core 0.2.1, Work 1.2.1 and Claude 1.1.1. Regenerate candidate evidence; prior 33 passing tests apply only to the earlier candidate.

## 0.2.0 — integrate PR #4 and PR #5

- Build on PR #5's profiles/PR-only structure with PR #4's approach: a root `CLAUDE.md` imports the core and Claude profile with `@`; add `profiles/COMPARISON.md`.
- `AGENTS.md` readers (ChatGPT Work, Codex) apply the chatgpt-work profile by default.
- Every profile rule is tagged `adds`/`refines <ID>`/`maps <ID>`, and tests check referenced shared rules exist; text duplicated by C12 removed. Claude profile 1.1.0 adds CL10–CL12.
- Core v0.2.0: C11 marked as refining C07; core version decoupled from toolkit VERSION; `CORE-SOURCE.json` pins normalized core-rule digests, restoring the offline drift test.
- Fix the broken link in the chatgpt-work Chinese profile; all Markdown relative links checked.

## 0.1.5 — multi-AI framework candidate

- Canonical core, separate Work 1.1.1 and Claude 1.0.0 profiles, paired languages, registry and cross-AI learning.
- All AI use PR-only: no direct formal-branch pushes or AI merges; authorized task branches prepare Draft PRs, owner merges.
- Preserve existing evidence runner and regressions; adapt profile structure tests and release inventory. Exact candidate evidence pending; no pass claimed.

## 0.1.4 — 2026-12-08 (Work branch candidate)

- Require equal candidate digests, expected test counts, a no-skip full suite and sealed evidence; add --check and structured counts.
- Use an explicit release allowlist and Git index reconciliation. Reject unsafe paths, symlinks and unapproved files; never scan untracked data.
- Evidence records source_commit and source_matches_commit (informational provenance). CORE-SOURCE.json pins normalized digests of both core-rule snapshots, checked offline by a test. README distinguishes the Work-branch version from the pinned shared core. Commit passing evidence regenerated on the exact candidate.
- Work overlay v1.1: compact English entry, pinned upstream core and on-demand workflow/testing/release guides; matching rule IDs check structure, not translation semantics.
- Local executable/synthetic-document fixture passed 28/28 tests; the Work candidate subsequently received full checkout verification in PR #3. Pending evidence cannot pass. No merge, deployment or CI configuration.

## 0.1.3 — 2026-12-08

- Fix: `verify()` raised `AttributeError` for non-object JSON (e.g. `[1]`, `null`); it now raises `ValueError`, keeping the fail-closed exception type.
- Fix: `run_example.py` no longer uses `assert` for outcome checks, so baseline and rollback checks still run under `python -O`.
- Add `scripts/refresh_evidence.py`, which runs tests and positive/negative examples in two clean copies and regenerates `evidence/validation.json` and `evidence/manifest.json`. `project_specific_content_hits` was dropped because no rerunnable check produced it.
- Add `tests/test_hardening.py`: non-object JSON, invalid JSON, malformed digests, example exit codes (including `-O`), manifest/file consistency and English/Chinese overlay section and bullet parity.
- Record chatgpt-work overlay v1.0 (41c79cc), which added `AGENTS.zh-TW.md` and rewrote `AGENTS.md`/`README.md` without refreshing evidence; this release regenerates it.
- Tests increase from 9 to 17. No real deployment, external CI or independent review.

## 0.1.2 — 2026-11-19

- Add separate Traditional Chinese and English blank kickoff forms, linked from both README language sections; eight equivalent fields contain no prefilled user data. Only these forms have the separate-language exception; code and permissions are unchanged.
- AI starting a new project must present all eight questions and ask about missing answers; confirm the first five before treating the plan as agreed, and resolve the rest before relevant actions.
- Rerun fixed tests and positive/negative cases; refresh evidence and digests.

## 0.1.1 — 2026-11-19

- Make workflow documentation project-agnostic; synchronize bilingual rules and the PR checklist.
- Code behavior is unchanged; rerun fixed tests and positive/negative cases and refresh evidence and file digests.

## 0.1.0 — 2026-11-19

- Initial public POC: workflow specification, AGENTS, PR/review/handoff templates and Sites adapter guidance.
- Pure Python synthetic artifacts, SHA-256 and fail-closed simulated deployment, health and rollback.
- Nine fixed tests, validation in two clean directories, deterministic builds and corrupted-artifact negative cases.
- No actual deployment setup, external CI configuration or independently enforced review/merge gate; not application or production acceptance.
- Documentation patch: full Traditional Chinese and English coexist on each Markdown page with language navigation; code and JSON remain single-source. Code behavior and acceptance thresholds are unchanged; tests and evidence were rerun/synchronized.

## Patch policy

Every patch records purpose, actual code changes, version, test commands, passed/failed/untested outcomes, artifact digests and limitations, synchronizing evidence and handoff. Changing only a version or release note is not functional progress.

[繁體中文 ↑](#zh-tw)
