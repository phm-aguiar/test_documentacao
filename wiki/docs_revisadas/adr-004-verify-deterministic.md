---
resumo: "A decision implements a hybrid approach for validating agent outputs, starting with deterministic structural checks and falling back to the LLM on failure. This method aims to minimize false positives and negatives while maintaining the efficiency of fast checks."
---

# ADR-004: Verify Deterministic — Deterministic validation of agent outputs

## Status
Accepted

## Context

The original `Verify(v)` operator used exclusively LLM-as-judge to evaluate worker outputs. The paper *Multi-Agent Systems in Production* warns that LLM-as-judge is poorly calibrated: *"We use deterministic checks (output format validation, citation existence checks, length constraints) instead of LLM evaluation at agent boundaries."* The LLM tends to be lenient with itself (same model) and critical with different models, resulting in false positives and false negatives.

Deterministic checks are objective, cost zero tokens, and catch structural failures that the LLM would ignore (e.g., empty file, anti-patterns of planning without action). However, deterministic checks do not evaluate semantic quality — a worker could generate code that compiles but does not implement what was requested.

## Decision

Verify deterministically first, LLM as fallback:

- `Verify(v)` first executes 5 deterministic checks:
    1. **Valid format**: is output valid JSON? Are expected fields present?
    2. **Artifact exists**: file created? Not empty?
    3. **Exit code**: `exit_code == 0`?
    4. **Minimum size**: output ≥ N chars?
    5. **Anti-patterns**: "I will create", "Let me plan" without concrete action?
- If all pass → approved without LLM (zero tokens)
- If any fail → scale to LLM (current behavior as fallback)
- Configurable mode: `verify_mode: "deterministic"` (default) or `"llm"` (skip checks, original behavior)

## Implications

### Positive
- Zero tokens in successful verification (majority of cases)
- Objective and reproducible — same checks produce same results
- Catches structural failures that LLM would ignore (e.g., empty file approved as "implementation complete")
- Benchmark: < 5% false positives in scenario with real failure
- Fallback LLM covers semantic quality that deterministic checks do not achieve

### Negative
- Deterministic checks are limited to structural validation — they do not evaluate functional correctness
- Regex-based anti-patterns can have false positives on legitimate outputs that mention planning
- Maintenance: new anti-patterns need to be added as new models emerge

### Neutral
- `verify_mode="llm"` preserves original behavior for compatibility
- Verify remains a common node in the graph (ADR-005 original maintained)

## Alternatives Considered

**Verify only deterministic (without LLM fallback)**
- Rejected: deterministic checks do not evaluate semantic quality — a worker could generate code that compiles but does not implement what was requested. The LLM fallback covers this gap.

**Verify only LLM (maintain original behavior)**
- Rejected: LLM-as-judge is lenient and expensive. The paper recommends deterministic checks as the first line of defense.

**Verify with numeric scoring (0-100)**
- Rejected: adds complexity without clear benefit. Binary checks (pass/fail) are more actionable and deterministic.

## References
- Paper: *Multi-Agent Systems in Production* (Kalvium Labs) — deterministic checks pattern
- Feature 005 spec: `specs/features/005-latte-hardening/spec.md`
- Feature 005 plan: `specs/features/005-latte-hardening/plan.md` (ADR-009 original)
- Verify operator: `.claude/skills/sdd/latte_coordination/lead_operators.py`
- LATTE Coordination: projects/42_Framework/features/[[001-latte-coordination|Feature 001: LATTE Coordination]]