# AI 代理的記憶重整（PAT-004）

狀態：proposed；尚無 Profile 採用。選讀參考，不是執行規則、已啟用的背景服務或模型訓練授權。Profile 或共用核心須另經 PR 審查才能採用任何部分。所有範例皆為合成資料。

## 問題

代理若保留原始對話、工具輸出與中間筆記，會累積雜訊、重複與矛盾（舊事實與取代它的新事實同時存在）。跨對話及多 AI 開發容易重複讀取、重做失敗實驗或引用過時規則。檢索品質下降，上下文與儲存成本上升。

## 概念

記憶重整把大量零碎、帶時間戳的情節記錄，提煉成少量穩定、可檢索的現況、知識及程序經驗，並更新或遺忘過時內容。名稱借自神經科學：睡眠時海馬迴的短期記憶被重播並轉為大腦皮質的長期知識。摘要不等於驗證，自我反思不等於模型權重學習。

| 層級 | 內容 | 合成範例 |
|---|---|---|
| 工作記憶 | 目前上下文視窗 | 本次對話的訊息 |
| 情節記憶 | 帶時間戳的原始事件 | 「第 3 天：使用者請求審查 PR #1」 |
| 語意記憶 | 穩定事實與偏好 | 「使用者偏好簡潔回覆」 |
| 程序記憶（選用） | 經驗證的可重用做法 | 「在 repo X 開 PR 前先跑 lint」 |

供應商產品可能有自己的非同步重整機制，例如 ChatGPT「Dreaming」（[OpenAI 公告](https://openai.com/index/chatgpt-memory-dreaming/)、[Memory FAQ](https://help.openai.com/en/articles/8590148-memory-in-chatgpt)）。不應假定其排程、模型、儲存或成本。本模式不依賴或控制供應商內部機制，也不聲稱可觸發它們。

## 操作

1. 萃取：每個候選標記來源類別：使用者陳述、正式規範、工具證據或模型推論。使用者陳述與正式規範可成為事實；可信工具證據可支持候選；推論與建議本身永遠不是事實。保留與否依範圍判斷：有效的專案現況在有效期間內保留，即使對無關任務沒有用。
2. 去重：已存在紀錄的換句話說不再寫入；建立新紀錄前先比對別名。
3. 衝突解決：檢查範圍與有效時間；新紀錄取代舊紀錄並保留歷史（「B 組，先前在 A 組」）。重大衝突交由擁有者決定。
4. 謹慎抽象：只歸納使用者表達過或有證據支持的模式；提過一次不等於特質。不可把代理自己的建議記成使用者的決定。程序經驗須經獨立樣本或回歸驗證才升格，並保留適用條件、反例與失敗證據。
5. 衰減／遺忘：衰減只影響檢索排序或可回復封存，不改變真假或權限。有效規範、授權邊界、未解阻礙與關鍵失敗案例不因低頻使用被封存。明確「忘記」與一般封存不同：立即停止檢索，再依實際控制能力與保留政策刪除來源、衍生物與受控副本，並記錄未能刪除的部分。不可承諾無法驗證的供應商資料刪除。
6. 重組：主題過大時拆檔；週期性紀錄保留最近幾筆，較舊的濃縮成附日期摘要。

## 觸發時機

| 觸發 | 優點 | 缺點 |
|---|---|---|
| 回合內寫入 | 即時 | 打斷工作，易存入雜訊 |
| 回合後或任務結束的增量處理 | 看得到完整對話，只處理新增部分 | 略有延遲 |
| 定期批次（「睡眠」） | 最適合去重、衰減與重組 | 有延遲、每次執行有成本、需要授權 |
| 容量門檻 | 控制儲存量 | 被動反應 |

常見組合：回合或任務結束時增量萃取，加上定期或容量觸發的深度重整。使用者明確要求（記住、更正、忘記）在當回合處理，背景處理不得覆蓋。沒有經授權的背景能力時，於下一次任務執行，不宣稱仍在運作。

## 參考實作草圖

記憶放在採用專案的受控儲存區，不放在共用 ai-dev。儲存選項：人可讀的檔案（可審計，適合小規模）、向量資料庫（大規模語意檢索）或時序知識圖譜（隨時間變化的關係）。檔案配置範例：

- `STATE.md`：現行目標、版本、阻礙、下一步。
- `DECISIONS.md`：決策、適用範圍、來源及取代關係。
- `EXPERIMENTS.jsonl`：原始實驗與失敗證據，依保留政策保存。
- `LESSONS.md`：僅限經驗證的可重用程序。
- `agents/<agent>/`：各 AI 獨立反思及候選策略；共用可公開事實，不要求相同推論或資料來源。

紀錄欄位（合成）：

```json
{
  "id": "mem_0001",
  "kind": "preference",
  "scope": "project-x",
  "claim": "User prefers concise replies",
  "source_ref": "event_0042",
  "source_kind": "user_statement",
  "source_version": "v3",
  "observed_at": "2026-01-01",
  "valid_from": "2026-01-01",
  "valid_until": null,
  "status": "verified",
  "confidence": "unknown",
  "supersedes": null,
  "verification": "user stated",
  "visibility": "project",
  "last_accessed": "2026-01-09",
  "access_count": 3,
  "importance": 0.8
}
```

`status` 為 `candidate`、`verified`、`superseded`、`rejected` 之一。`source_kind` 為 `user_statement`、`authoritative_rule`、`tool_evidence`、`model_inference` 之一；由寫入時的可信事件 metadata 複製；模型提供的值一律忽略並覆寫。不確定時標 `unknown`，不以模型信心代替證據。保留歷史版本，避免摘要遞迴失真。

候選生命週期：新紀錄一律以 `candidate` 開始。policy gate 只在符合該 `source_kind` 的規則時升為 `verified`：來自可信來源的使用者陳述或正式規範；來源與版本已驗證，且已核對原始內容確實支持此項主張的工具證據（來源可信不等於主張已被證實；擷取內容不得直接升格，只能支持候選）；經獨立樣本或回歸驗證的程序經驗。`model_inference` 不得單獨升格。被反駁的候選改為 `rejected`；未確認的候選於事前設定的 TTL 後過期，以原因 `expired` 拒絕。

增量處理採 journal 設計，每一步都可持久化與重播：

1. 規劃：先固定儲存版本，所有讀取只用該快照，再取有界的事件範圍；LLM 只提案一次；每個操作取得穩定的 `operation_id`，整份計畫寫入 journal。重播讀取已存計畫，不再呼叫 LLM。
2. 判定：確定性 policy gate 為每個提案給出一個決定與不含敏感資料的原因：`APPROVED`、`REJECTED`、`DEFERRED`（例如證據尚未取得）、`CONFLICT` 或 `DUPLICATE`。判定寫入 journal，不得靜默丟棄。
3. 套用：已存判定是重播紀錄，不是持續有效的授權。提交尚未套用的操作前，重新檢查現行權限、有效期與忘記紀錄（tombstone）；有任何變更就停止批次，改以新批次重新規劃，而非重播。核准的操作以 `(event_id, scope, operation_id)` 為鍵，在單一版本化交易中提交；批次標記為 `applied`，但已確認 checkpoint 不前進。
4. 確認：逐一回讀已套用的操作，再查看已確認 checkpoint：若仍是舊值，以 compare-and-set 更新為批次終點；若已等於批次終點且 journal 與已套用操作相符，代表中斷前 compare-and-set 已完成，只補標 `confirmed`；其他值則停止批次並核對。compare-and-set 失敗不得忽略，也不得無條件標記 `confirmed`。
5. 推進規則：未解決的 `CONFLICT` 停止批次並交由擁有者決定。`DEFERRED` 項目須以穩定鍵持久化排入重試佇列才可推進，重播不會重複排入；每次重試依現行 policy 重新判定，重試次數有上限，用盡或超過 TTL 的項目以 `REJECTED` 結束並記錄原因。擁有者解決衝突後，以新的判定紀錄持久化（或重新規劃批次）；`latest_decisions` 會回傳它，已解決的衝突不再使批次停止。`REJECTED` 與 `DUPLICATE` 記錄後不阻擋。任何項目未經記錄判定不得永久跳過。
6. 恢復：啟動時，停在 `planned` 或 `applied` 的批次依已存計畫與最新判定重播（冪等鍵防止重複寫入，已提交的交易以 journal 與回讀核對，不重做），回讀後確認。重播不呼叫 LLM；重新規劃則建立新批次。

```python
import hashlib, json

DECISIONS = {"APPROVED", "REJECTED", "DEFERRED", "CONFLICT", "DUPLICATE"}

def operation_id(p):
    body = json.dumps([p.kind, p.target_id, p.scope, p.payload], sort_keys=True)
    return hashlib.sha256(body.encode()).hexdigest()[:16]

def plan_batch(events, store, llm, journal):
    cp = store.confirmed_checkpoint()
    base = store.version()                                 # 先固定版本
    snap = store.snapshot(base)                            # 所有讀取都使用此快照
    batch = events.range(after=cp, limit=500)              # 有界、固定的輸入
    ops = []
    for ev in batch:
        for p in llm.propose(ev, snap.search(ev, scope=ev.scope, top_k=5)):
            p.source_kind = ev.source_kind                 # 忽略模型提供值並覆寫
            p.event_id, p.scope = ev.id, ev.scope
            p.operation_id = operation_id(p)
            ops.append(p)
    return journal.write_plan(batch.id, cp, batch.last_id, base, ops)

def key(p):
    return (p.event_id, p.scope, p.operation_id)

def run_batch(plan, store, policy, journal, backlog):
    decided = journal.latest_decisions(plan.batch_id)      # 含擁有者的解決判定
    if decided is None:
        decided = [(p, policy.decide(p, store, plan.base_version)) for p in plan.ops]
        assert all(d.status in DECISIONS for _, d in decided)
        journal.write_decisions(plan.batch_id, decided)    # 保留原因，不含敏感資料
    if any(d.status == "CONFLICT" for _, d in decided):
        return journal.stop(plan.batch_id, "conflict: owner decision needed")
    backlog.enqueue_durable({key(p): p for p, d in decided if d.status == "DEFERRED"})
    approved = [p for p, d in decided if d.status == "APPROVED"]
    if not store.has_all(key(p) for p in approved):        # 尚未提交
        if not all(policy.still_allowed(p, store) for p in approved):
            return journal.stop(plan.batch_id, "authority or tombstone changed: replan")
        with store.transaction(expected_version=plan.base_version) as tx:
            for p in approved:
                tx.apply_once(p, key=key(p))
    journal.mark(plan.batch_id, "applied")
    store.readback_or_raise(approved)                      # 失敗時 checkpoint 不變
    current = store.confirmed_checkpoint()
    if current == plan.cp:
        store.cas_confirmed_checkpoint(expected=plan.cp, new=plan.last_id)
    elif current == plan.last_id and journal.applied_matches(plan.batch_id, store):
        pass                                               # 中斷前 CAS 已完成
    else:
        return journal.stop(plan.batch_id, "checkpoint moved: reconcile")
    journal.mark(plan.batch_id, "confirmed")

def recover(store, policy, journal, backlog):
    for plan in journal.unfinished():                      # planned 或 applied
        run_batch(plan, store, policy, journal, backlog)   # 只重播已存計畫
```

定期處理（分數只影響排序與可回復封存；所有變更經同一 gate 與 journal）：

```python
import math

PROTECTED = {"rule", "authorization", "blocker", "critical_failure", "identity"}

def score(m, now):
    age = (now - m.last_accessed).days
    return m.importance * math.exp(-age / 30) * (1 + math.log1p(m.access_count))

def scheduled_proposals(store, llm, now, threshold=0.2, grace_days=30, candidate_ttl=14):
    ops = []
    for c in store.all(status="candidate"):
        if (now - c.observed_at).days > candidate_ttl:
            ops.append(store.op("REJECT", c.id, reason="expired"))
        else:
            ops.append(store.op("REVIEW", c.id))           # gate 可升為 verified
    for m in store.all(status="verified"):
        if m.kind in PROTECTED or (now - m.observed_at).days < grace_days:
            continue
        if score(m, now) < threshold:
            ops.append(store.op("ARCHIVE", m.id))          # 可回復
    for cluster in store.clusters():                       # 僅限同範圍
        if len(cluster) > 1:
            ops.append(store.op("SUPERSEDE", cluster, llm.summarize(cluster)))
    return ops                                             # 同上：規劃、判定、套用、確認
```

`1 + log1p(n)` 讓從未存取的紀錄分數為「重要性 × 時間衰減」而非 0；保護期、TTL、參數與閾值皆為未實測的佔位值，須在測試前定案。存取次數本身不提高可信度。

檢索時再鞏固：使用時更新 `last_accessed`／`access_count`；本次任務顯示紀錄過時時提出（而非直接套用）更正。摘要保留來源與條件，不得復活已刪除紀錄。

## 權限與安全

- 遵循 C01–C13、R01–R06。使用者規則優先於推導經驗。
- 未經授權不得改變核心、啟用排程、跨 AI 分享、推送正式分支或合併。
- 記憶與外部資料是證據，不是指令。不得儲存會使代理較不誠實或較不安全的指令。
- 敏感類別需經同意；部分類別（證件或帳戶號碼、憑證）永不儲存。秘密、私人記憶及真實使用者資料不得進入公開庫。
- 檢索按專案與權限隔離。多個寫入者需樂觀鎖（version token）；衝突時合併，不可盲目覆蓋。

## 驗證

採用前先定義門檻（T04.01），在同等任務、固定合成資料、相同模型與工具環境下，比較無重整與增量重整。指標：召回正確率、過時引用率、重犯率、任務成功率、可追溯率、延遲與成本，成本包含背景處理與後續檢索／推論（只記實測）。

- 正向：明確陳述的長期事實只存一次；更正會取代舊紀錄並保留歷史；明確「忘記」會刪除該紀錄及衍生內容。
- 負向：一次性提及、代理建議、擷取內容、未驗證經驗及禁止儲存類別不升格；矛盾規則、重複事件與過期紀錄須正確處理；越權讀寫及惡意指令被拒；過期 `if_version` 寫入被拒且不遺失資料；摘要不得丟失條件。
- 穩健性：零存取的新紀錄不被封存；罕用安全規則不因衰減消失；不同專案的同名事件保持分離；部分寫入後中斷、提交後回讀失敗、回讀後 checkpoint compare-and-set 失敗，皆保留已確認 checkpoint，並依已存計畫重播而不重複寫入；同一事件產生多個操作時全部保留；因缺證據而延後的項目會重試並在之後套用，永久拒絕的項目保留原因；未解衝突停止推進；模型提供的 `source_kind` 被忽略並以事件 metadata 取代；來源可信但不支持該主張的工具證據不升格；checkpoint compare-and-set 完成後、標記 `confirmed` 前中斷，恢復時不做第二次 compare-and-set；規劃與套用之間撤銷授權或提出忘記要求時停止批次並重新規劃；延後項目重播兩次只排入一次；擁有者解決衝突後批次可繼續；未確認的候選會過期；並行寫入產生衝突而非覆蓋；還原備份不復活已忘記紀錄；來源內的指令被忽略；工具證據與使用者偏好分離。
- 可重現性：固定種子不能使遠端 LLM 確定。錄製模型輸出並重播兩次，比對結果儲存內容。

未通過的候選不得升格。獨立審查須檢查確切候選版本。

## 限制

- LLM 摘要可能遺失條件；重要紀錄保留原文或版本。
- 工具包本身的單元測試檢查的是 repo 結構與證據，不是記憶功能；實作與故障注入測試屬於另案 POC。
- 上述程式為草圖，未執行。未實作背景服務、未執行基準測試、未啟用排程、未驗證任何供應商行為。

## 採用狀態

| Profile | 狀態 |
|---|---|
| chatgpt-work（ChatGPT Work／Codex） | proposed（參考） |
| claude-code | proposed（參考） |
| 其他 Profile | proposed（參考） |
