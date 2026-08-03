resumo: "The ADR-002 implements a timeout system for the dispatcher with a heartbeat as a fallback, combining preventive timeouts with reactive safety. This prevents downstream worker blocking and allows graceful degradation in the pipeline."

# ADR-002: Timeout Enforcement — Per-agent Timeouts, Fallback, Graceful Degradation

## Status
Accepted

## Context

The original LATTE relied exclusively on heartbeat (H=4 rounds, ~48s) to detect straggler workers. This created two problems: (a) downstream workers were blocked waiting for the heartbeat to detect the straggler, and (b) there was no graceful degradation — the pipeline simply stopped.

The paper *Multi-Agent Systems in Production* recommends preventive timeouts with fallback: *"For some agents, a timeout means 'skip this step and continue with partial results.' For others, it means 'abort the entire workflow.'"* The combination of preventive timeout + reactive heartbeat forms two layers of protection with distinct responsibilities.

## Decision

Timeout as decorator on dispatcher, heartbeat as safety net:

- Timeout applied in `dispatcher.py` via `asyncio.wait_for` with `operator_timeout` seconds (default 45s)
- On timeout: executes `fallback_fn` registered by the task (default: `{"status": "timeout", "output": "Task exceeded time limit"}`)
- Timeout triggers before heartbeat (45s vs 48s), but heartbeat remains as a safety net for workers that respond but don't produce (e.g., infinite loop without network timeout)
- Exposure via `--operator-timeout` on CLI and field `operator-timeout` in the frontmatter of `tasks.md`

## Consequences

### Positive
- Downstream workers are not blocked — they receive the fallback immediately after a timeout.
- Graceful degradation: pipeline produces partial results instead of aborting.
- Two layers of protection: timeout (preventive, 45s) + heartbeat (reactive, 48s).
- Configurable per feature — critical tasks can have a higher timeout.

### Negative
- An overly aggressive timeout can cut off legitimate tasks that need more time.
- The default fallback is generic — specific tasks need a custom `fallback_fn` to produce a useful sentinel value.
- `asyncio.wait_for` does not capture workers in an infinite loop without await (a rare case with delegate_task).

### Neutral
- Heartbeat kept as safety net — not replaced, but complemented.
- Default behavior (without configured timeout) preserves original behavior.

## Alternatives Considered

**Timeout via `signal.SIGALRM`**
- Rejected: (a) SIGALRM is Unix-only, (b) doesn't work with `asyncio`, (c) `delegate_task` is already async-compatible. `asyncio.wait_for` is cross-platform and testable.

**Timeout without fallback (complete abort)**
- Rejected: loses work already done and violates the resilience principle of the paper. DAGs with 5+ tasks rarely justify a complete abort for 1 failure.

**Increase heartbeat threshold (H=2 instead of separate timeout)**
- Rejected: heartbeat is reactive (detects after the fact), not preventive. Downstream workers would still be blocked for 2 rounds (~24s).

## References
- Paper: *Multi-Agent Systems in Production* (Kalvium Labs) — with_timeout decorator pattern
- Feature 005 spec: `specs/features/005-latte-hardening/spec.md`
- Feature 005 plan: `specs/features/005-latte-hardening/plan.md` (ADR-007 original)
- Heartbeat original: `.claude/skills/sdd/latte_coordination/heartbeat.py`