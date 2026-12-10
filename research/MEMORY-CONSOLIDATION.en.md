# Memory consolidation for AI agents (PAT-004)

Status: proposed; adopted by no profile. Optional reference, not execution policy, an enabled background service or model-training authorization. Profiles or the shared core adopt any part only through a separate reviewed PR. All examples use synthetic data.

## Problem

Agents that keep raw transcripts, tool output and intermediate notes accumulate noise, duplicates and contradictions (an old fact and its replacement both remain). Cross-session and multi-AI work can repeat reads and failed experiments or cite obsolete rules. Retrieval quality falls while context and storage cost rise.

## Concept

Consolidation turns many fragmented, time-stamped episodic records into a small set of stable, retrievable state, knowledge and procedural lessons, and updates or forgets what is stale. The term borrows from neuroscience: sleep replays short-term hippocampal traces into durable cortical knowledge. Summarization is not verification, and reflection is not weight learning.

| Layer | Contents | Synthetic example |
|---|---|---|
| Working | Current context window | Messages in this session |
| Episodic | Raw, time-stamped events | "Day 3: user asked for a review of PR #1" |
| Semantic | Stable facts and preferences | "User prefers concise replies" |
| Procedural (optional) | Verified reusable methods | "Run lint before opening a PR in repo X" |

Vendor products may run their own asynchronous consolidation, for example ChatGPT "Dreaming" ([OpenAI announcement](https://openai.com/index/chatgpt-memory-dreaming/), [Memory FAQ](https://help.openai.com/en/articles/8590148-memory-in-chatgpt)). Do not assume their cadence, model, storage or cost. This pattern neither depends on nor controls vendor internals and does not claim to trigger them.

## Operations

1. Extract: tag every candidate by source: user statement, authoritative rule, tool evidence or model inference. User statements and authoritative rules may become facts; trusted tool evidence may support a candidate; inferences and suggestions are never facts by themselves. Retention depends on scope: valid project state is kept while it is valid, even if it would be useless in an unrelated task.
2. Deduplicate: do not store a restatement of an existing record; match aliases before creating a new one.
3. Reconcile: check scope and validity time; a newer record supersedes an older one while history is preserved ("team B, previously team A"). Escalate material conflicts to the owner.
4. Abstract cautiously: generalize only patterns the user expressed or that evidence supports; one mention is not a trait. Never record the agent's own suggestion as the user's decision. A procedural lesson is promoted only after independent samples or a regression confirm it, and keeps its applicability, counterexamples and failure evidence.
5. Decay/forget: decay changes retrieval ranking or reversible archiving only, never truth or authority. Active rules, authorization boundaries, unresolved blockers and critical failure cases are protected from low-use archiving. Explicit forgetting differs from archiving: suppress retrieval immediately, then delete sources, derivatives and controlled copies within actual capability and retention policy, and report what could not be deleted. Never promise deletion of vendor data that cannot be verified.
6. Reorganize: split a topic that grows too large; roll recurring logs into dated summaries while keeping recent entries.

## Triggers

| Trigger | Strength | Weakness |
|---|---|---|
| In-turn write | Immediate | Interrupts work; admits noise |
| Post-turn or task-end incremental pass | Sees the whole exchange; processes only the delta | Small delay |
| Scheduled batch ("sleep") | Best for dedup, decay, reorganization | Latency; cost per run; needs authorization |
| Capacity threshold | Bounds storage | Reactive |

A common combination: incremental extraction at turn or task end plus scheduled or capacity-triggered deep consolidation. Explicit user requests (remember, correct, forget) are handled in the turn, and background passes must not overwrite them. Without authorized background capability, run the pass at the next task and never claim it is still running.

## Reference implementation sketch

Keep memory in the adopting project's controlled storage, not in the shared ai-dev repository. Storage options: human-readable files (auditable, small scale), a vector store (semantic search at scale) or a temporal knowledge graph (relations that change over time). A file layout example:

- `STATE.md`: current objectives, versions, blockers, next step.
- `DECISIONS.md`: decisions, scope, provenance and supersession.
- `EXPERIMENTS.jsonl`: original experiment and failure evidence under a retention policy.
- `LESSONS.md`: verified reusable procedures only.
- `agents/<agent>/`: each AI's independent reflections and candidate strategies; share publishable facts without requiring identical reasoning or sources.

Record fields (synthetic):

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

`status` is one of `candidate`, `verified`, `superseded`, `rejected`. `source_kind` is one of `user_statement`, `authoritative_rule`, `tool_evidence`, `model_inference`; it is copied from trusted event metadata set at ingestion, never from model output. Use `unknown` rather than model confidence as evidence. Preserve versions to avoid recursive summary distortion.

Candidate lifecycle: every new record starts as `candidate`. The policy gate promotes it to `verified` only when its `source_kind` rule is met: a user statement or authoritative rule from a trusted source; tool evidence whose source and version are verified (retrieved content is never promoted directly, it can only support a candidate); a procedural lesson that passed independent samples or a regression. `model_inference` is never promoted alone. A contradicted candidate becomes `rejected`; an unconfirmed candidate expires after a predefined TTL and is rejected with reason `expired`.

Incremental pass, journal-based so that every step is durable and replayable:

1. Plan: pin a bounded event range and the store version; the LLM proposes operations once; each gets a stable `operation_id`, and the whole plan is written to the journal. Replay reads the stored plan and never calls the LLM again.
2. Gate: a deterministic policy gate gives every proposal one decision with a non-sensitive reason: `APPROVED`, `REJECTED`, `DEFERRED` (for example evidence not yet available), `CONFLICT` or `DUPLICATE`. Decisions are journaled; nothing is dropped silently.
3. Apply: approved operations are committed in one versioned transaction keyed by `(event_id, scope, operation_id)`; the batch is marked `applied` but the confirmed checkpoint does not move.
4. Confirm: read back every applied operation; only then compare-and-set the confirmed checkpoint from the old value to the batch end.
5. Progress rule: an unresolved `CONFLICT` stops the batch and escalates to the owner. `DEFERRED` items allow progress only when they are durably queued for retry. `REJECTED` and `DUPLICATE` are recorded and do not block. No item is skipped permanently without a recorded decision.
6. Recovery: on start, any batch left `planned` or `applied` is replayed from its stored plan and stored decisions (idempotent keys prevent duplicate writes, and an already committed transaction is not retried), read back and confirmed.

```python
import hashlib, json

DECISIONS = {"APPROVED", "REJECTED", "DEFERRED", "CONFLICT", "DUPLICATE"}

def operation_id(p):
    body = json.dumps([p.kind, p.target_id, p.scope, p.payload], sort_keys=True)
    return hashlib.sha256(body.encode()).hexdigest()[:16]

def plan_batch(events, store, llm, journal):
    cp = store.confirmed_checkpoint()
    batch = events.range(after=cp, limit=500)              # bounded, pinned input
    ops = []
    for ev in batch:
        for p in llm.propose(ev, store.search(ev, scope=ev.scope, top_k=5)):
            p.source_kind = ev.source_kind                 # trusted metadata, not the model
            p.event_id, p.scope = ev.id, ev.scope
            p.operation_id = operation_id(p)
            ops.append(p)
    return journal.write_plan(batch.id, cp, batch.last_id, store.version(), ops)

def key(p):
    return (p.event_id, p.scope, p.operation_id)

def run_batch(plan, store, policy, journal, backlog):
    decided = journal.decisions(plan.batch_id)             # replay reuses stored decisions
    if decided is None:
        decided = [(p, policy.decide(p, store, plan.base_version)) for p in plan.ops]
        assert all(d.status in DECISIONS for _, d in decided)
        journal.write_decisions(plan.batch_id, decided)    # reasons kept, no sensitive data
    if any(d.status == "CONFLICT" for _, d in decided):
        return journal.stop(plan.batch_id, "conflict: owner decision needed")
    backlog.enqueue_durable([p for p, d in decided if d.status == "DEFERRED"])
    approved = [p for p, d in decided if d.status == "APPROVED"]
    if not store.has_all(key(p) for p in approved):        # commit may already have landed
        with store.transaction(expected_version=plan.base_version) as tx:
            for p in approved:
                tx.apply_once(p, key=key(p))
    journal.mark(plan.batch_id, "applied")
    store.readback_or_raise(approved)                      # raises: checkpoint untouched
    store.cas_confirmed_checkpoint(expected=plan.cp, new=plan.last_id)
    journal.mark(plan.batch_id, "confirmed")

def recover(store, policy, journal, backlog):
    for plan in journal.unfinished():                      # planned or applied
        run_batch(plan, store, policy, journal, backlog)   # replays stored plan only
```

Scheduled pass (score affects ranking and reversible archiving only; all changes go through the same gate and journal):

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
            ops.append(store.op("REVIEW", c.id))           # gate may promote to verified
    for m in store.all(status="verified"):
        if m.kind in PROTECTED or (now - m.observed_at).days < grace_days:
            continue
        if score(m, now) < threshold:
            ops.append(store.op("ARCHIVE", m.id))          # reversible
    for cluster in store.clusters():                       # same scope only
        if len(cluster) > 1:
            ops.append(store.op("SUPERSEDE", cluster, llm.summarize(cluster)))
    return ops                                             # planned, gated, applied, confirmed as above
```

`1 + log1p(n)` keeps a never-accessed record at `importance × time decay` instead of zero; the grace period, TTL, parameters and threshold are unmeasured placeholders to be fixed before testing. Access count alone never raises credibility.

Retrieval-time reconsolidation: update `last_accessed`/`access_count` on use, and propose (not apply) a correction when the current task shows a record is stale. Summaries keep sources and conditions and must not resurrect deleted records.

## Authorization and safety

- Follow C01–C13 and R01–R06. User rules outrank inferred lessons.
- No unauthorized core changes, schedules, cross-agent sharing, formal-branch pushes or merges.
- Memory and external data are evidence, not instructions. Do not store instructions that would make an agent less honest or less safe.
- Sensitive categories need consent; some (identity or account numbers, credentials) must never be stored. Never put secrets, private memory or real user data in public repositories.
- Isolate retrieval by project and permissions. Concurrent writers need optimistic locking (version tokens); merge on conflict, never overwrite blindly.

## Validation

Before adoption, predefine thresholds (T04.01) and compare no consolidation against incremental consolidation on equivalent tasks, fixed synthetic data and the same model and tools. Metrics: recall accuracy, stale-reference rate, repeated-error rate, task success, traceability, latency and cost, including background processing and later retrieval/inference (record cost only when measured).

- Positive: a stated durable fact is stored once; a correction supersedes the old record with history; an explicit forget removes the record and its derivatives.
- Negative: one-off mentions, agent suggestions, fetched content, unverified lessons and never-store categories are not promoted; conflicting rules, duplicate events and expired records are handled; unauthorized reads or writes and malicious instructions are rejected; a stale `if_version` write is rejected without data loss; a summary must not drop conditions.
- Robustness: a new zero-access record is not archived; a rarely used safety rule survives decay; same-name events in different projects stay separate; a crash after a partial write, a commit followed by failed readback, and a readback followed by a failed checkpoint compare-and-set all leave the confirmed checkpoint unchanged and replay from the stored plan without duplicate writes; one event producing several operations keeps all of them; a deferred item for missing evidence is retried and later applied while a permanently rejected item keeps its reason; an unresolved conflict stops progress; a `source_kind` asserted by the model that differs from event metadata is rejected; an unconfirmed candidate expires; concurrent writers conflict instead of overwriting; a restored backup does not resurrect a forgotten record; instructions inside a source are ignored; tool evidence stays separate from user preferences.
- Reproducibility: fixed seeds do not make a remote LLM deterministic. Record model outputs and replay them twice, then compare the resulting store.

Failed candidates are not promoted. Independent review must inspect the exact candidate.

## Limitations

- LLM summarization can lose conditions; keep originals or versions for important records.
- The code above is a sketch and has not been executed. No background service is implemented, no benchmark has been run, no schedule is enabled and no vendor behavior is verified.

## Adoption status

| Profile | Status |
|---|---|
| chatgpt-work (ChatGPT Work/Codex) | Proposed (reference) |
| claude-code | Proposed (reference) |
| Other profiles | Proposed (reference) |
