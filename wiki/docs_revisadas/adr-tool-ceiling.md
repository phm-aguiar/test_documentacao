resumo: "O ADR-007 estabelece um limite ideal de 5-8 ferramentas por agente em sistemas multi-agente, reduzindo a carga cognitiva dos trabalhadores e minimizando o erro na escolha das ferramentas. Isso é implementado através do uso de toolsets personalizados para cada tipo de tarefa."

# ADR-007: Tool Ceiling — Limit of tools per agent (5-8 ideal)

## Status
Accepted

## Context

In the original LATTE, workers inherited all available system tools (20+), but in practice each type of worker only needed 4-6 tools. The paper *Multi-Agent Systems in Production* recommends specialization: *"Specializing agents means each one sees 4-6 relevant tools instead of the full library."*

The excess of tools has two costs: (a) ~2K extra tokens in the system prompt per worker (each tool with schema occupies ~300 tokens), (b) increased probability of the worker choosing the wrong tool (paradox of choice). The `delegate_task` from claude already supports `toolsets` natively — no need to reinvent.

## Decision

Toolsets per task via `delegate_task` (existing API):

- `dispatcher.py` passes `toolsets` in the spawn of the worker based on the type of task (Dev, QA, DevOps)
- Default mapping (`TOOLSET_MAP`):
  - **Dev**: `[terminal, file, patch, read_file, search_files]` — 5 tools
  - **QA**: `[terminal, file, read_file, search_files]` — 4 tools
  - **DevOps**: `[terminal, file, process]` — 3 tools
- Configurable per task in `tasks.md` (field `toolsets: [terminal, file]`)
- Workers receive only the tools from their toolset — reduction from 20+ to 4-6

## Consequences

### Positive
- Reduction of ~2K tokens in the system prompt per worker (20+ tools → 4-6)
- Reduced decision surface — worker chooses between 4-6 tools, not 20+
- Natural specialization: Dev tools for Dev, QA tools for QA
- Existing API from `delegate_task` — zero new infrastructure
- Configurable per task for special cases (e.g., task that needs `docker`)

### Negative
- Worker cannot use a tool outside their toolset even if needed (e.g., Dev doesn't have `process`)
- Default mapping may not cover all cases — atypical tasks need manual configuration
- If `tasks.md` does not specify `toolsets`, the default is applied (may be surprising)

### Neutral
- Original behavior (all tools) preserved if `toolsets` is not passed
- `delegate_task` already supports the parameter — change is only in the dispatcher

## Alternatives Considered

**Tool filtering in context scoping (post-spawn)**
- Rejected: (a) tools are defined in the system prompt before spawn, (b) filtering post-spawn does not reduce tokens, (c) `delegate_task` already has the `toolsets` parameter at the right moment.

**Global tool ceiling (same toolset for all workers)**
- Rejected: Dev, QA, and DevOps have different needs. A single toolset would be too restrictive for Dev or too permissive for QA.

**Dynamic tool discovery (worker decides which tools it needs)**
- Rejected: adds complexity and cost (worker would spend LLM calls deciding tools). Static mapping by role is sufficient and deterministic.

## References
- Paper: *Multi-Agent Systems in Production* (Kalvium Labs) — agent specialization with 4-6 tools
- Feature 005 spec: `specs/features/005-latte-hardening/spec.md`
- Feature 005 plan: `specs/features/005-latte-hardening/plan.md` (ADR-011 original)
- claude `delegate_task` API: parameter `toolsets`
- Dispatcher module: `.claude/skills/sdd/latte_coordination/dispatcher.py`