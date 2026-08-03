# Context Engineering (Engenharia de Contexto)

Distinct from prompt engineering (which optimizes *instructions*), context engineering generates *what goes into* the model's window: active memory compression, token budget allocation, and cache utilization (KV/prefix cache).

## Core Problems

- **Context bloat:** In the ReAct cycle (Reason → Act → Observe), each iteration reprocesses the entire history — system prompt, tool schemas, terminal outputs. Cost accumulates quadratically; saturated context degrades reasoning ("lost in the middle").
- **Fixed cost of lifecycle files:** `CLAUDE.md` and equivalents do not have lazy-loading — they are injected integrally into every session *and every spawned sub-agent*. In multi-agent pipelines like [[sdd|LATTE]], the cost is multiplied by worker. Recommended target: 300–600 tokens, only invariants; the rest goes to skills (on-demand load) or to the wiki (indexed retrieval).
- **Brute force anti-pattern:** Giving an agent unrestricted `grep`/`find`/`cat` over a knowledge base forces graph reconstruction on every query. The alternative is indexed retrieval — in this repo, experiential memory (`cli_query.py --semantic --hybrid`, local embeddings + BM25, zero API cost).

## Pruning Techniques (long-horizon)

- **Blind truncation fails:** Cutting history by token count erases lessons from failed attempts → the agent re-attempts errors already overcome.
- **Active compression ("sawtooth"):** The model itself marks exploration phases and, upon closing each phase, condenses a structured summary (learned facts, dead-ends, verdict) that replaces the dirty messages. In Claude Code this corresponds to automatic context summarization + LATTE rule to summarize completed tasks every 4 turns.
- **Memory anchors:** Before compressing, explicitly register decisions that must survive compression.

## Source Reliability

The original source is a report generated without verifiable citations (metrics like "7M tokens", "22.7%", and the key `claudeMdExcludes` are unconfirmable). General principles: solid. Specific numbers: treat as illustrative. See [[token-sparing-playbook]] for what was actually applied in this repo.