# Building AI Agents: Architecture, Trade-offs, and What We've Learned

> LangChain abandoned after the 3rd project. Claude 3.5 Sonnet as default. Tool design > model selection. Eval infra before the agent. What actually works in production.

## Summary

Article from Kalvium Labs documenting the architecture journey for AI agents systems for clients in compliance, analytics, content generation, and customer support. Decisions that changed between projects: LangChain was abandoned for production after the 3rd system (abstraction costs more than convenience), Claude 3.5 Sonnet established as default model (better instruction following and tool-calling accuracy), tool design as the most underestimated decision (5-8 well-designed tools outperform 15-20 poorly designed ones), and evaluation infrastructure built before the agent (dataset of 50-100 test cases, metrics for completion rate, tool accuracy, step efficiency, latency p50/p95, cost per task).

## Key Contributions

### 1. Framework Choice: Why LangChain Was Abandoned

**LangChain optimizes for demo in 30min, production needs other things**: observability, error recovery, deterministic tool routing, and the ability to debug why the agent made a specific decision at 3am.

**Three critical problems**:
- **Painful debugging**: Simple error ("model returned JSON in wrong format") becomes a 40-line stack trace traversing multiple layers of abstraction.
- **Version instability**: API changes significantly between 0.1.x and 0.2.x. Dependency instability is a liability in production.
- **Cost of abstraction**: Wrappers that add method overhead without adding reliability. For 500 requests/day, you want to know exactly what is being sent to the API.

**Solution: minimalist custom loop** (~30 lines): explicit loop with `llm.chat(messages, tools=tools)`, direct tool execution, logging per step (input, output, latency). Advantages: zero hidden abstractions, explicit error handling, easy to add guardrails, rate limiting, cost tracking. Setup cost: 2-4 extra hours, paid in debugging at 3am.

**When to still use LangChain**: prototypes, internal tools, agents with simple logic where abstraction overhead doesn't matter.

### 2. Model Selection Based on Production Data

<table>
  <thead>
    <tr>
      <th>Use Case</th>
      <th>Model</th>
      <th>Why</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Interactive agent (default)</td>
      <td>Claude 3.5 Sonnet</td>
      <td>Better instruction following + tool use</td>
    </tr>
    <tr>
      <td>Structured data extraction</td>
      <td>GPT-4o (structured output)</td>
      <td>Valid JSON guaranteed, always</td>
    </tr>
    <tr>
      <td>Batch document processing</td>
      <td>Llama 3.1 70B</td>
      <td>10x cost reduction</td>
    </tr>
    <tr>
      <td>Simple classification</td>
      <td>Claude Haiku / GPT-4o-mini</td>
      <td>Fast + cheap for simple tasks</td>
    </tr>
    <tr>
      <td>Code generation within agents</td>
      <td>Claude 3.5 Sonnet</td>
      <td>Superior code quality</td>
    </tr>
  </tbody>
</table>

**Claude 3.5 Sonnet** wins in: multi-step instruction following, tool-calling accuracy (fewer malformed calls), context utilisation (uses information from earlier turns), competitive cost with GPT-4o.

**GPT-4o** when structured output is a hard requirement: populate databases, generate reports, typed API integration. JSON schema → Valid JSON, every time.

**Open-source** (Llama 3.1 70B, Mixtral) for batch: 80-90% of the quality at 10-20% of the cost. Do not use for interactive agents — latency and reliability gap still matters.

### 3. Tool Design: The Most Underestimated Decision

> "A well-designed tool with a mediocre model outperforms a poorly-designed tool with the best model. Every time."

**4 principles**:
1. **One tool = one action**: `manage_database` (CRUD) confuses the model. Four separate tools (`create_record`, `get_record`, `update_record`, `delete_record`) work better.
2. **Descriptive names and parameters**: `search_knowledge_base(query: str, max_results: int)` > `search(q: str, n: int)`. The model reads name and description to decide when to use it.
3. **Structured errors, not stack traces**: "No records found matching that query. Try broadening the search terms." → message the model can use for recovery.
4. **Limit the tool set**: 5-8 tools significantly outperform 15-20 tools, even when the larger set is technically more capable.

**Real case — Compliance Agent**: 5 tools (`search_call_transcripts`, `get_compliance_rules`, `score_compliance`, `generate_report`, `flag_violation`) handle compliance analysis in thousands of calls. Adding `summarize_call` or `compare_agents` degraded performance — the model used them unnecessarily.

### 4. Evaluation Infrastructure: Build Before the Agent

**Dataset of 50-100 test cases** per agent before deployment:
```json
{
  "task": "Find all compliance violations for Agent Smith in March 2026",
  "expected_tools": ["search_call_transcripts", "get_compliance_rules", "score_compliance"],
  "expected_output_contains": ["violation", "Smith", "March"],
  "max_acceptable_steps": 5,
  "max_acceptable_latency_ms": 8000
}
```

**Metrics tracked**: task completion rate, tool accuracy (called the right tools with correct parameters?), step efficiency (how many steps vs minimum necessary), latency p50/p95, cost per task (total API costs), failure modes (model error, tool error, ambiguous input, max steps exceeded).

**Golden rule**: changed the prompt? Run eval. Switched model? Run eval. Added new tool? Run eval. Without a baseline, you're guessing. And in production AI, guessing is expensive.

### 5. Common Errors (Committed and Corrected)

1. **Overloaded system prompt**: 3,000 words trying to cover every edge case underperform 500 words with: role statement (2 sentences) + tool usage guidelines (1 paragraph) + output format (1 example) + explicit constraints ("Never do X").
2. **Not handling partial failures**: When a tool call fails in a multi-step sequence, the agent frequently hallucinates a result or enters a retry loop. Solution: explicit fallback — if `search_call_transcripts` returns zero results, the agent tells the user, doesn't try 5 query reformulations.
3. **Ignoring cost**: Complex agent (8 tool calls/query) can cost $0.50-$2.00/interaction. At 1,000 queries/day = $500-$2,000/day. Solution: cost budgets per task, tracking from day one, cheap models for simple routing decisions.

## Application in the 42_Framework

### Addressable Gaps

<table>
  <thead>
    <tr>
      <th>Area</th>
      <th>Article Standard</th>
      <th>Status in 42_Framework</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Framework</b></td>
      <td>Minimalist custom loop over LangChain</td>
      <td>✅ 42_Framework is custom, does not use LangChain</td>
    </tr>
    <tr>
      <td><b>Model selection</b></td>
      <td>Matrix by use case (Sonnet default, GPT-4o structured, Llama batch)</td>
      <td>⚠️ Fixed model per configuration, no routing by task type</td>
    </tr>
    <tr>
      <td><b>Tool design</b></td>
      <td>One tool = one action, 5-8 tools, descriptive names</td>
      <td>⚠️ Tools tend to be multifunctional; no explicit limit on tool count</td>
    </tr>
    <tr>
      <td><b>Eval infra</b></td>
      <td>Dataset 50-100 cases, 6 metrics, run on every change</td>
      <td>❌ No automated eval dataset; manual tests</td>
    </tr>
    <tr>
      <td><b>Cost tracking</b></td>
      <td>Cost budget per task, tracking from day one</td>
      <td>❌ No cost tracking; LLM calls not accounted for</td>
    </tr>
    <tr>
      <td><b>System prompt</b></td>
      <td>500 words max, role + guidelines + example + constraints</td>
      <td>⚠️ Long prompts without size optimization</td>
    </tr>
    <tr>
      <td><b>Partial failures</b></td>
      <td>Explicit fallback, no blind retry loop</td>
      <td>⚠️ Retry without escape strategy</td>
    </tr>
  </tbody>
</table>

### Suggested Actions

1. **Model routing by task type**: Implement selection matrix — Claude Sonnet for planning/interactive, GPT-4o for structured output, Llama for batch. Feature candidate for cost optimization.
2. **Tool set audit**: Review framework tools — ensure one action per tool, descriptive names, limit to 5-8 tools per agent. Tool count ceiling as design constraint.
3. **Eval dataset**: Create a dataset of 50-100 test cases for the 42_Framework covering expected tools, output characteristics, max steps, max latency. Integrate into CI/CD.
4. **Cost tracking**: Add `total_cost_usd` to agent state, calculate after each LLM call, enforce budget limits ($0.50 soft, $2.00 hard).
5. **System prompt compression**: Audit current prompts, reduce to ~500 words with structure Role → Guidelines → Example → Constraints.