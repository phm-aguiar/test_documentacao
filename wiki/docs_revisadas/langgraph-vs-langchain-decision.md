# LangGraph vs LangChain in Production

> 12 projetos. 4 rewrites. O que quebrou, o que LangGraph resolve, e quando custom loop é melhor que ambos.

## O Que Cada Um Faz Bem

<table>
  <thead>
    <tr>
      <th>Framework</th>
      <th>Bom pra</th>
      <th>Ruim pra</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>LangChain (LCEL)</b></td>
      <td>RAG pipelines, document Q&A, chains lineares</td>
      <td>Branching condicional, state management, human-in-the-loop</td>
    </tr>
    <tr>
      <td><b>LangGraph</b></td>
      <td>Stateful agents, conditional routing, persistência, approval gates</td>
      <td>Debugging ainda pior que custom loop, serialização frágil</td>
    </tr>
    <tr>
      <td><b>Custom Loop</b></td>
      <td>Fine-grained observability, cost tracking, error handling explícito</td>
      <td>Rápido de build (mais código boilerplate)</td>
    </tr>
  </tbody>
</table>

## Decision Matrix (do paper)

<table>
  <thead>
    <tr>
      <th>Situação</th>
      <th>Usar</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>RAG pipeline, document Q&A</td>
      <td>LangChain</td>
    </tr>
    <tr>
      <td>Tool-calling agent linear, 1-2 tools</td>
      <td>LangChain</td>
    </tr>
    <tr>
      <td>Protótipo</td>
      <td>LangChain</td>
    </tr>
    <tr>
      <td>Conditional branching baseado em tool results</td>
      <td>LangGraph</td>
    </tr>
    <tr>
      <td>Human-in-the-loop approval</td>
      <td>LangGraph</td>
    </tr>
    <tr>
      <td>State persistence across sessions</td>
      <td>LangGraph</td>
    </tr>
    <tr>
      <td>Multi-step com parallel sub-tasks</td>
      <td>LangGraph</td>
    </tr>
    <tr>
      <td><b>Fine-grained error handling e observability</b></td>
      <td><b>Custom loop</b> ← LATTE</td>
    </tr>
    <tr>
      <td><b>Tight latency + debugging complexo</b></td>
      <td><b>Custom loop</b> ← LATTE</td>
    </tr>
  </tbody>
</table>

## Validação do LATTE

Nossa escolha de **custom loop** (orchestrator.py) é validada pelo paper:
- "Custom loop is ~100 lines of Python with no framework magic"
- "Every state transition is explicit. Error handling is exactly what you wrote"
- "When something breaks at 2 AM, the stack trace points to your code"

O paper confirma: LangGraph é overkill quando você precisa de controle fino sobre observabilidade — exatamente o caso do LATTE com métricas customizadas (overwrite rate, wasted chars, idle rounds, straggler p95).

## Onde LangGraph Ainda Ganharia

1. **Checkpointing** — LangGraph faz `interrupt_before` + resume com `invoke(None, config)` em 1 linha. Nosso ADR-002 (grafo só em memória) significa que crash perde tudo.
2. **Human-in-the-loop** — Approval gates compilados no grafo, não bolted-on.
3. **Cross-graph state sharing** — LangGraph tem padrão emergente; nosso multi-graph ainda é manual.

Mas o paper é claro: *"Only migrate if the current system is actively causing problems."*

## Lições de Migração

- "Migration cost: 2-5 days for a mid-sized agent. Not worth it unless you need a specific LangGraph feature."
- "LangGraph v0.2+ is significantly more stable than earlier versions."
- "Design the TypedDict before writing any node code — saves a day of rework."
- "Testing the full graph is tedious. Write node-level unit tests + 2-3 integration tests."