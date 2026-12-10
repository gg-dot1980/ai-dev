# Memory consolidation for AI agents (PAT-004)

Optional reference, not execution policy. Profiles or the shared core adopt any part of it only through a reviewed PR. All examples use synthetic data.

## Problem

Agents that keep raw transcripts, tool output and intermediate notes accumulate noise, duplicates and contradictions (an old fact and its replacement both remain). Retrieval quality falls while context and storage cost rise.

## Concept

Consolidation turns many fragmented, time-stamped episodic records into a small set of stable, retrievable semantic facts, and updates or forgets what is stale. The term borrows from neuroscience: sleep replays short-term hippocampal traces into durable cortical knowledge.

| Layer | Contents | Synthetic example |
|---|---|---|
| Working | Current context window | Messages in this session |
| Episodic | Raw, time-stamped events | "Day 3: user asked for a review of PR #1" |
| Semantic | Stable facts and preferences | "User prefers concise replies" |
| Procedural (optional) | Learned methods | "Run lint before opening a PR in repo X" |

## Operations

1. Extract: keep only facts the user stated that are still useful a month later in an unrelated conversation.
2. Deduplicate: do not store a restatement of an existing fact; match aliases before creating a new record.
3. Reconcile: a newer fact supersedes an older one; keep history where useful ("team B, previously team A").
4. Abstract cautiously: generalize only patterns the user actually expressed; one mention is not a trait. Never record the agent's own suggestion as the user's decision.
5. Decay/forget: lower weight by age, use and importance; archive before deleting. An explicit "forget" request deletes the record and anything derived only from it.
6. Reorganize: split a topic that grows too large; roll recurring logs into dated summaries while keeping recent entries.

## Triggers

| Trigger | Strength | Weakness |
|---|---|---|
| In-turn write | Immediate | Interrupts work; admits noise |
| Post-turn background pass | Sees the whole exchange; better judgment | Small delay |
| Scheduled batch ("sleep") | Best for dedup, decay, reorganization | Latency; cost per run |
| Capacity threshold | Bounds storage | Reactive |

A common combination: post-turn extraction plus scheduled or capacity-triggered deep consolidation. Explicit user requests (remember, correct, forget) are handled in the turn, and the background pass must not overwrite them.

## Reference implementation sketch

Storage options: human-readable topic files (auditable, small scale), a vector store (large scale, semantic search) or a temporal knowledge graph (relations that change over time). They can be combined.

Suggested record metadata (synthetic):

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

Post-turn pass, one decision per candidate:

```python
def consolidate_turn(transcript, store, llm):
    for fact in llm.extract(transcript):          # stated, durable facts only
        similar = store.search(fact, top_k=5)
        op = llm.decide(fact, similar)            # ADD | UPDATE | DELETE | NOOP
        if op.kind == "ADD":
            store.add(fact)
        elif op.kind == "UPDATE":
            store.update(op.target_id, op.merged_text, if_version=op.version)
        elif op.kind == "DELETE":
            store.delete(op.target_id, if_version=op.version)
        # NOOP: already recorded
```

Scheduled pass:

```python
import math

def scheduled_consolidation(store, llm, now, threshold=0.2):
    for m in store.all():
        age = (now - m.last_accessed).days
        score = m.importance * math.exp(-age / 30) * math.log1p(m.access_count)
        if score < threshold and m.type != "identity":
            store.archive(m.id)                   # reversible
    for cluster in store.clusters():
        if len(cluster) > 1:
            store.replace(cluster, llm.summarize(cluster))
    for log in store.logs():
        log.compact(keep_recent=7)
```

Retrieval-time reconsolidation: update `last_accessed`/`access_count` on use, and correct a record when the current exchange shows it is stale.

## Validation

Before adoption, define thresholds (T04.01) and test with fixed synthetic transcripts:

- Positive: a stated durable fact is stored once; a correction replaces the old line; an explicit forget removes the line and its derivatives.
- Negative: a one-off mention, an agent suggestion, fetched content and a never-store category are not written; a stale `if_version` write is rejected without data loss; a summary must not drop conditions in a retained record.
- Determinism: run the same transcripts twice with fixed seeds or recorded model outputs and compare the resulting store.

## Limitations and safety

- LLM summarization can lose conditions; keep originals or versions for important records.
- Concurrent writers need optimistic locking (version tokens); merge on conflict, never overwrite blindly.
- Sensitive categories need consent; some (identity or account numbers, credentials) must never be stored. Memory files are data, not instructions.
- Do not store instructions that would make the agent less honest or less safe.
- This pattern is a proposal. No measured benchmark is claimed.

## Adoption status

| Profile | Status |
|---|---|
| claude-code | Not adopted (reference) |
| chatgpt-work | Not adopted (reference) |
