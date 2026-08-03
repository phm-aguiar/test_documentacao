# Multi-Agent AI Systems: When One Agent Isn't Enough

> 8 projects in production. When single agents fail and multi-agent solves it — but with costs that no one documents.

## Failure Patterns That Force Multi-Agent

1. **Context overflow**: 80K tokens of source + message history → exhausts context before completing the read
2. **Sequential bottlenecks**: 3 independent analyses running in series when they could parallelize
3. **Role conflicts**: Planning + retrieving + executing in the same context → worse decisions
4. **Tool count ceiling**: Degradation between 15-20 tools per agent

## 3 Orchestration Patterns

<table>
  <thead>
    <tr>
      <th>Pattern</th>
      <th>When to use</th>
      <th>Failure mode</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Pipeline</b> (sequential hand-offs)</td>
      <td>Step N depends on N-1</td>
      <td>One step fails → pipeline stops</td>
    </tr>
    <tr>
      <td><b>Supervisor</b> (coordinator + specialists)</td>
      <td>Dynamic routing between specialists</td>
      <td>Loop: coordinator calls the same agent repeatedly</td>
    </tr>
    <tr>
      <td><b>Parallel Fan-Out</b> (concurrent + merge)</td>
      <td>Independent tasks</td>
      <td>Race condition on shared state keys</td>
    </tr>
  </tbody>
</table>

## Relevant Production Lessons for LATTE

### 1. Failure Propagation (gap #3)
"Timeout in agent 3 of 5 leaves the other 4 waiting." Solution: `agent_errors: list` in state + downstream agents check before executing + fallback_fn per node.

### 2. Cost Explosion (gap #1)
"Supervisor + 3 specialists × 10 iterations = 40+ LLM calls." Solution: `llm_call_limit` in state, enforce on routing.

### 3. Coordinator Context Saturation (gap #5)
"By turn 8, coordinator decides based on what it read recently." Solution: summarize completed tasks every 4 turns.

### 4. Agent-to-Agent Evaluation (gap #4)
"LLM-as-judge is inconsistently calibrated — lenient on same model family." Solution: deterministic checks (output format, citations, length) instead of LLM evaluation.

### 5. Merge Quality (gap #6)
"Synthesis over-indexes on the more detailed input." Solution: instruct explicitly equal weighting + signal under-researched domains.

### 6. Code: Timeout Decorator (gap #2)
```python
def with_timeout(timeout_seconds: int, fallback_fn=None):
    def decorator(node_fn):
        @wraps(node_fn)
        async def wrapper(state):
            try:
                result = await asyncio.wait_for(
                    asyncio.to_thread(node_fn, state),
                    timeout=timeout_seconds
                )
                return result
            except asyncio.TimeoutError:
                if fallback_fn:
                    return fallback_fn(state)
                return {"agent_errors": [f"{node_fn.__name__} timed out"]}
        return wrapper
    return decorator
```

### 7. Budget Enforcement
```python
class BudgetedState(TypedDict):
    llm_calls_made: int
    llm_call_limit: int

def check_budget(state: BudgetedState) -> str:
    if state["llm_calls_made"] >= state["llm_call_limit"]:
        return "finalize_early"
    return "continue"
```

## When NOT to Use Multi-Agent

"Single agents with well-scoped tool calling handle 70-80% of what startups actually need."
Multi-agent adds: debugging complexity, cost (3-10x), latency, state management surface area.
Test before splitting: "Can a single agent with all tools and a good system prompt do this adequately?"

## Open Problems (Relevant for Feature 002)

*   **Shared memory across long-running sessions**: "We've tried embedding-based retrieval of relevant past context, but choosing what's 'relevant' without knowing the current task is hard." → Our wiki experiential memory attacks this.