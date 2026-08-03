# ADR-005: Summarization Strategy — Context Compression in Long Sessions

## Status
Accepted

## Context

In the original LATTE, after round 8, the `completed_tasks` context for the Lead could reach 3,000 tokens, causing *context saturation*: the Lead would start deciding based only on what it read last, ignoring tasks completed at the beginning of execution. The paper *Multi-Agent Systems in Production* documents this phenomenon: *"By turn 8 in a supervisor pattern, the 'completed tasks' context can be 3,000 tokens. We now summarize completed tasks every 4 turns."*

The number 4 is not arbitrary — it comes from Kalvium Labs experiments with 8 projects. Summarizing more frequently wastes unnecessary LLM calls; summarizing less frequently means the context has already saturated.

## Decision

Context summarization every 4 rounds, based on the paper:

- Field `completed_summary: str = ""` in `CoordinationGraph` — cumulative summary
- Field `round_since_summary: int = 0` — counter of rounds since last summarization
- Every 4 rounds (`round_since_summary >= 4`), the Lead summarizes `completed_tasks` into 1-2 lines
- Template: "Summary (rounds 1-4): [T001, T002] completed. [T001] implemented X, [T002] configured Y."
- Lead receives `completed_summary` + last 4 rounds (not full history)
- Reset `round_since_summary` after summarization
- Optional: do not activate if `completed_tasks < 5`

## Consequences

### Positive
- Prevention of context saturation — the Lead maintains a complete view of progress
- Significant reduction in tokens for the Lead's context (3,000 → ~500 tokens for history)
- Deterministic: fixed interval of 4 rounds, no dependency on tokenizer
- Progressive summarization: each summary incorporates the previous one, maintaining continuity

### Negative
- Costs 1 extra LLM call every 4 rounds to generate the summary
- Summarization may lose subtle details of worker outputs
- If `completed_tasks < 5`, summarization does not activate — short runs do not benefit

### Neutral
- Default behavior (without `completed_summary`) preserves original execution
- 4-round interval is fixed — not adaptive

## Alternatives Considered

**Adaptive summarization (based on tokens, not rounds)**
- Rejected: (a) counting tokens of `completed_tasks` is fragile (depends on the model's tokenizer), (b) rounds are deterministic, (c) the paper already tested 4 rounds as a sweet spot.

**Summarization every round**
- Rejected: wastes unnecessary LLM calls. The context does not saturate in 1-3 rounds. The paper shows that 4 rounds is the optimal point.

**No summarization (truncate context by size)**
- Rejected: blind truncation loses critical information. Summarization preserves semantically what matters.

**Complete state pruning (discard completed tasks)**
- Rejected: completed tasks contain information the Lead may need to decide about future tasks (e.g., "T003 already implemented X, T007 does not need to redo").

## References
- Paper: *Multi-Agent Systems in Production* (Kalvium Labs) — context summarization every 4 turns
- Feature 005 spec: `specs/features/005-latte-hardening/spec.md`
- Feature 005 plan: `specs/features/005-latte-hardening/plan.md` (ADR-010 original)
- Orchestrator module: `.claude/skills/sdd/latte_coordination/orchestrator.py`