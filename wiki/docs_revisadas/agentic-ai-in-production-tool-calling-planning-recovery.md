# Agentic AI in Production: Tool-Calling, Planning, Recovery

> 6 agentic systems in production, 23 bugs debugged, 4 failure patterns. What broke and how they fixed it — tight schemas, loops with hard limits, typed recovery, and tracing.

## Summary

Kalvium Labs article documenting 6 AI agentic systems in production. After debugging 23 failures in customer deployments, they identified 4 patterns that account for almost all: malformed tool calls (loose schemas), infinite planning loops, error cascades, and context overflow. The article details tested engineering solutions: JSON schemas with machine-enforceable constraints (`enum`, `format`, `minimum`/`maximum`), step limits in code (not in the system prompt), typed error taxonomy with automatic recovery by type, and complete session tracing (messages + tool inputs/outputs + cost per step).

## Main Contributions

### 1. Robust Tool-Calling Design

**Tight vs loose schemas**: With open schemas (`"filters": {"type": "object"}`), 14% of tool calls failed validation in production. After adding machine-enforceable constraints — `enum` for allowed values, `format: "date"` for ISO 8601 dates, `minimum`/`maximum` for numeric ranges — the failure rate dropped to 2.1%. Descriptions are hints, not guardrails; the model ignores descriptive constraints when they conflict with what it thinks the user wants.

**Idempotency for writes**: Any tool that modifies state needs an idempotency key (`uuid4()`). Critical scenario: a tool call succeeds on the server but the network drops before the response → agent sees timeout → retry without idempotency creates a duplicate. This pattern is absent in most reviewed codebases.

**Structured results**: Return objects (with `count`, `records[]`, typed fields) instead of strings. The model references `records[0].id` directly, without needing to interpret "the first one was John Smith" from inconsistent prose. Critical for sessions with 12+ steps where context is saturated.

### 2. Planning Architectures with Limits

**Loops with hard limits in code**: `MAX_PLANNING_STEPS` and `MAX_TOOL_CALLS` in the agent's loop, not in the system prompt. Adjust based on task complexity: 5 steps for simple data retrieval, 20 for a multi-source research agent. Log every session that hits the limit as a signal of a task being too complex or a loop in a specific subtask.

**Hierarchical planning**: For tasks with 10+ steps, a planner model generates a structured plan (JSON schema, no tools), then an executor runs each step with focused context and scoped tool set. Advantages: lean context per executor, fewer hallucinated tool calls, explicit `steps required` vs `optional`. Tradeoff: +1 model call of latency/cost.

**Testable completion criteria in code**: Don't trust the model's sense of "done". Validate `required_output_keys` + `validation_fn` programmatically (e.g., `isinstance(records, list) and count == len(records)`). For code-writing agents: syntax check + test cases pass.

### 3. Typed Error Recovery (Non-Cascading)

**Error taxonomy in 6 types**: `TRANSIENT` (retry with exponential backoff), `INVALID_INPUT` (return to model with context, no blind retry), `PERMISSION` (scale to human), `NOT_FOUND` (route alternative or fail gracefully), `RATE_LIMIT` (retry after delay), `FATAL` (for the agent).

**Infrastructure handles transient, model doesn't see**: Retries and rate limits are resolved in infra without surfacing to the model. The model only receives a final result or structured error after retry exhaustion. Keeps context clean and avoids the model "learning" from the error narrative.

**Checkpoint-based session recovery**: Save `AgentCheckpoint` (messages, completed_steps, timestamp) after each complete step. Allows resuming a 20-step session that failed at step 14 from step 13, without restarting from zero. Used for batch agents (30-120s); storage overhead not worth it for real-time chat agents.

### 4. Observability: Complete Tracing

**Session trace as data structure**: `ToolCallTrace` (tool_name, input_params, output, error, latency_ms, attempt_number) → `StepTrace` (step_number, input_tokens, output_tokens, tool_calls[], latency_ms, cost_usd) → `SessionTrace` (session_id, task, steps[], outcome, total_cost, total_latency).

Without trace, debugging an agent is archaeology. With trace: pull a specific session, find the step where reasoning diverged, identify schema problem, planning limit, or system prompt issue.

**Open-source tools**: LangSmith (good in the LangChain ecosystem), Braintrust (more model-agnostic). Time built its own format in 2 days for integration with cost tracking and to handle differences of message structure between Anthropic and OpenAI.

**Parallel tool calls**: Log parallel batch as a single step with multiple `ToolCallTrace` entries. Flattening into sequential corrupts timing data.

## Application to 42_Framework

### Addressable Gaps

<table>
  <thead>
    <tr>
      <th>Area</th>
      <th>Article Pattern</th>
      <th>Status in 42_Framework</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Tool schemas</b></td>
      <td>Machine-enforceable constraints (`enum`, `format`, `min`/`max`)</td>
      <td>⚠️ Tools defined with descriptions, without machine-enforceable validation</td>
    </tr>
    <tr>
      <td><b>Step limits</b></td>
      <td>`MAX_PLANNING_STEPS` and `MAX_TOOL_CALLS` in code</td>
      <td>⚠️ max-rounds=40 in LATTE, without distinction tool vs planning</td>
    </tr>
    <tr>
      <td><b>Error taxonomy</b></td>
      <td>6 types with automatic recovery by type</td>
      <td>❌ No taxonomy; heartbeat detects inactivity but doesn't classify errors</td>
    </tr>
    <tr>
      <td><b>Idempotency</b></td>
      <td>`idempotency_key` on all writes</td>
      <td>❌ Not implemented; risk of duplicates on retry</td>
    </tr>
    <tr>
      <td><b>Completion criteria</b></td>
      <td>Programmatic validation of done</td>
      <td>⚠️ Depends on model declaring done, without external check</td>
    </tr>
    <tr>
      <td><b>Session tracing</b></td>
      <td>Complete trace with cost per step</td>
      <td>❌ Textual logging, no trace structure</td>
    </tr>
    <tr>
      <td><b>Hierarchical planning</b></td>
      <td>Planner + executor per step</td>
      <td>❌ Only flat ReAct via LATTE coordination graph</td>
    </tr>
    <tr>
      <td><b>Checkpointing</b></td>
      <td>Resume from step N after crash</td>
      <td>❌ G_t only in memory (ADR-002)</td>
    </tr>
  </tbody>
</table>

### Suggested Actions

1. **Hardening of tool schemas** (Feature 005): Add `enum`, `format`, `minimum`/`maximum` to framework tool definitions. Goal: reduce tool call failures from ~14% to <3%.
2. **Error taxonomy + recovery**: Implement `ErrorType` enum with 6 types and automatic handler. Transient errors resolved in infra without polluting model context.
3. **Step budget enforcement**: Separate `max_planning_steps` from `max_tool_calls` in the LATTE coordination loop. Force-finalize with partial result upon hitting limit.
4. **Session tracing**: Structure `SessionTrace` with tool calls, tokens, cost, and latency per step. Essential for production debugging.
5. **Idempotency keys**: Add automatic `idempotency_key` on all write operations. Prevent duplicates on post-timeout retry.