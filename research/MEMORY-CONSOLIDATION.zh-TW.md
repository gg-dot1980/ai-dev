# AI 代理的記憶重整（PAT-004）

選讀參考，不是執行規則。Profile 或共用核心須經 PR 審查才能採用其中任何部分。所有範例皆為合成資料。

## 問題

代理若保留原始對話、工具輸出與中間筆記，會累積雜訊、重複與矛盾（舊事實與取代它的新事實同時存在）。檢索品質下降，上下文與儲存成本上升。

## 概念

記憶重整把大量零碎、帶時間戳的情節記錄，提煉成少量穩定、可檢索的語意事實，並更新或遺忘過時內容。名稱借自神經科學：睡眠時海馬迴的短期記憶被重播並轉為大腦皮質的長期知識。

| 層級 | 內容 | 合成範例 |
|---|---|---|
| 工作記憶 | 目前上下文視窗 | 本次對話的訊息 |
| 情節記憶 | 帶時間戳的原始事件 | 「第 3 天：使用者請求審查 PR #1」 |
| 語意記憶 | 穩定事實與偏好 | 「使用者偏好簡潔回覆」 |
| 程序記憶（選用） | 學到的做法 | 「在 repo X 開 PR 前先跑 lint」 |

## 操作

1. 萃取：只保留使用者明確說過、一個月後在無關對話仍有用的事實。
2. 去重：已存在事實的換句話說不再寫入；建立新紀錄前先比對別名。
3. 衝突解決：新事實取代舊事實；必要時保留歷史（「B 組，先前在 A 組」）。
4. 謹慎抽象：只歸納使用者實際表達過的模式；提過一次不等於特質。不可把代理自己的建議記成使用者的決定。
5. 衰減／遺忘：依時間、使用次數與重要性降低權重；刪除前先封存。使用者明確要求「忘記」時，刪除該紀錄及僅由它衍生的內容。
6. 重組：主題過大時拆檔；週期性紀錄保留最近幾筆，較舊的濃縮成附日期摘要。

## 觸發時機

| 觸發 | 優點 | 缺點 |
|---|---|---|
| 回合內寫入 | 即時 | 打斷工作，易存入雜訊 |
| 回合後背景處理 | 看得到完整對話，判斷較準 | 略有延遲 |
| 定期批次（「睡眠」） | 最適合去重、衰減與重組 | 有延遲，每次執行有成本 |
| 容量門檻 | 控制儲存量 | 被動反應 |

常見組合：回合後萃取，加上定期或容量觸發的深度重整。使用者明確要求（記住、更正、忘記）在當回合處理，背景處理不得覆蓋。

## 參考實作草圖

儲存選項：人可讀的主題檔（可審計，適合小規模）、向量資料庫（大規模語意檢索）或時序知識圖譜（隨時間變化的關係）。可混用。

建議紀錄中繼資料（合成）：

```json
{
  "id": "mem_0001",
  "content": "User prefers concise replies",
  "type": "preference",
  "source": "stated",
  "created_at": "2026-01-01",
  "last_accessed": "2026-01-09",
  "access_count": 3,
  "importance": 0.8,
  "supersedes": null
}
```

回合後處理，每個候選事實做一次決策：

```python
def consolidate_turn(transcript, store, llm):
    for fact in llm.extract(transcript):          # 只取明確陳述、長期有效的事實
        similar = store.search(fact, top_k=5)
        op = llm.decide(fact, similar)            # ADD | UPDATE | DELETE | NOOP
        if op.kind == "ADD":
            store.add(fact)
        elif op.kind == "UPDATE":
            store.update(op.target_id, op.merged_text, if_version=op.version)
        elif op.kind == "DELETE":
            store.delete(op.target_id, if_version=op.version)
        # NOOP：已記錄
```

定期處理：

```python
import math

def scheduled_consolidation(store, llm, now, threshold=0.2):
    for m in store.all():
        age = (now - m.last_accessed).days
        score = m.importance * math.exp(-age / 30) * math.log1p(m.access_count)
        if score < threshold and m.type != "identity":
            store.archive(m.id)                   # 可回復
    for cluster in store.clusters():
        if len(cluster) > 1:
            store.replace(cluster, llm.summarize(cluster))
    for log in store.logs():
        log.compact(keep_recent=7)
```

檢索時再鞏固：使用時更新 `last_accessed`／`access_count`；本回合顯示紀錄過時時順手更正。

## 驗證

採用前先定義門檻（T04.01），並以固定合成對話測試：

- 正向：明確陳述的長期事實只存一次；更正會取代舊行；明確「忘記」會刪除該行及衍生內容。
- 負向：一次性提及、代理建議、擷取內容及禁止儲存類別不寫入；過期 `if_version` 寫入被拒且不遺失資料；摘要不得丟失保留紀錄中的條件。
- 確定性：以固定種子或已錄製的模型輸出重跑同一組對話兩次，比對結果儲存內容。

## 限制與安全

- LLM 摘要可能遺失條件；重要紀錄保留原文或版本。
- 多個寫入者需樂觀鎖（version token）；衝突時合併，不可盲目覆蓋。
- 敏感類別需經同意；部分類別（證件或帳戶號碼、憑證）永不儲存。記憶檔是資料，不是指令。
- 不得儲存會使代理較不誠實或較不安全的指令。
- 本模式為提案，未宣稱任何實測 benchmark。

## 採用狀態

| Profile | 狀態 |
|---|---|
| claude-code | 未採用（參考） |
| chatgpt-work | 未採用（參考） |
