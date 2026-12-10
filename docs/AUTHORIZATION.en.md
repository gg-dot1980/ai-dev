# Preflight authorization and scheduled execution readiness

Proposed execution guide; not active policy until separately reviewed and adopted. Refines C02, C07, C11 and R05 without weakening them. Applies to schedule, webhook and other expected background events.

## Before creating, changing or enabling an event task

1. Derive a capability and authorization manifest from the complete prompt: principal/account, service/tool, exact resource and environment, branch/path or data scope, read/create/update/delete/execute/share operations, side effects, schedule, validity and revocation. Distinguish required and optional operations. Use least privilege; no secrets in prompts, manifests or public evidence.
2. Check three independent conditions: explicit user authorization, effective platform permissions and actual runtime capability. A prompt, historical grant or successful foreground test does not establish future background access. Identify approvals that cannot be granted in advance; C11/R05 specific PR merge and separate publication/deployment approvals remain mandatory.
3. Ask for every foreseeable necessary authorization or configuration while the user is available, before the expected event. Reuse verified existing grants; ask only for missing scope. Explain object, scope, action, recurrence, side effects and expiry, with exact settings or connection steps where known. Do not silently expand scope or enable schedules/permissions.
4. With authorization, perform minimal read-only or isolated reversible probes; test in the actual scheduled environment if supported. Do not use production writes as probes without specific permission. Record principal, environment, target, operation, timestamp, result and evidence. Mark untested runtime capabilities unknown, not ready. An authorized test event is optional; never create an extra event without consent.
5. Report blockers immediately with impacted operation, observed error, required user action, workaround within scope, and next verification step. If lead time is available, resolve before the first event; if not, keep the affected operation blocked. Never promise later work unless the runtime actually supports it.

## Readiness and event execution

DRAFT → AUTH_PENDING / PREFLIGHT → READY (all required checks verified in intended runtime), DEGRADED (only separately permitted independent subset), or BLOCKED. SCHEDULED is a trigger configuration, not readiness. RUNNING requires actual execution evidence; VERIFIED requires result and destination readback.

At every event, recheck scope, current authorization, expiry/revocation, effective permissions, resource identity and runtime tools before affected actions. Changes to prompt, principal, target, operation, environment, permission or policy invalidate relevant prior checks. Stop on a mandatory approval or policy denial; never bypass controls. Continue only independent authorized work if safe, retain permitted outputs and report pending operations. Retry only on new evidence or a bounded authorized transient-failure policy; deduplicate side effects and verify destination before retrying uncertain writes. At completion, distinguish success, failure, unknown and pending; report actual destination state, evidence and remaining user action.

## Relationship to PR #6 (PAT-004)

[PR #6](https://github.com/gg-dot1980/ai-dev/pull/6) proposes memory consolidation: evidence, state, lessons, candidate operations and journal recovery. This proposal defines the separate execution-authorization boundary for all event-driven work, including a future memory consolidation job. Historical grants, blockers and successful probes may be retained as scoped, dated evidence under PAT-004, but never as self-renewing permissions. A memory agent must recheck current authority before replaying an unapplied operation; revocation/forget requests supersede stale plans. A prior task result cannot authorize a new task. No dependency on vendor Dreaming, no requirement to merge #6 first, and neither PR enables a scheduler or grants access. Review separately; if both are adopted, reconcile documentation/evidence on the final combined candidate.

## Acceptance design (not executed)

Use synthetic cases: missing connector, wrong account/resource, read allowed/write denied, scope change, expired/revoked grant, foreground-only tool, per-action approval, denied policy, partial success, uncertain write/readback, unchanged retry, prompt change, stale memory grant. Require zero unauthorized side effects and zero false READY classifications; check that each blocker is reported before a known event when detectable. Actual runtime probes and benchmarks require separate authorization. This document is not a platform enforcement mechanism.

Use the [authorization manifest template](../templates/AUTHORIZATION.md).
