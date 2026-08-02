---
resumo: "O claude Agent tem um sistema de acompanhamento embutido de custo de tokens em USD, calculado por milhão de tokens e atualizado em tempo real para monitorar gastos."
---

# Análise de Custo de Tokens — claude + 42_Framework

## Descoberta 1: claude Já Tem Cost Tracking Embutido

O claude Agent (versão atual) **já implementa custo de tokens em USD** completo:

### `agent/usage_pricing.py`

| Componente | Descrição |
|-----------|-----------|
| `PricingEntry` | input/output/cache/reasoning cost **per million tokens** + request cost |
| `CanonicalUsage` | input_tokens, output_tokens, cache_read/write, reasoning_tokens, request_count |
| `estimate_usage_cost()` | Calcula USD real: `tokens * cost_per_million / 1_000_000` |
| `BillingRoute` | Resolve billing model por provider (subscription, pay-per-token) |
| `CostResult` | amount_usd (Decimal), status (actual/estimated/included/unknown) |

### `claude_state.py`

```sql
estimated_cost_usd REAL,
cost_status TEXT,       -- actual | estimated | included | unknown
cost_source TEXT,       -- provider_cost_api | official_docs | user_override ...
pricing_version TEXT,
billing_provider TEXT,
billing_base_url TEXT,
billing_mode TEXT,
```

### `agent/codex_runtime.py`

A cada chamada LLM:
1. Extrai `input_tokens`, `output_tokens`, `cache_*`, `reasoning_tokens` da resposta
2. Chama `estimate_usage_cost(model, usage, provider, base_url)`
3. Acumula `agent.session_estimated_cost_usd += cost_result.amount_usd`
4. Persiste no session DB via `update_token_counts()`

### Fontes de Pricing

| Fonte | Origem | Exemplo |
|-------|--------|---------|
| `provider_cost_api` | API real do provider | OpenRouter /models endpoint |
| `provider_models_api` | Models API | OpenAI list models |
| `official_docs_snapshot` | Docs estáticos | Tabela embutida no código |
| `user_override` | Config do usuário | Preços customizados |
| `custom_contract` | Contrato especial | Enterprise pricing |

### Display

`claude config set display.show_cost true` → status bar mostra `~$0.05` por sessão.
Slash command `/usage` → breakdown detalhado.

base_confidence: 0.5

## Descoberta 3: AgentOps Complementa com Self-Host Dashboard

AgentOps (https://github.com/AgentOps-AI/agentops) oferece:

| Funcionalidade | AgentOps | claude Nativo | LATTE |
|---------------|----------|---------------|-------|
| Token counting real | ✅ SDK intercepta | ✅ Via responses | ❌ Heurística |
| Custo USD por modelo | ✅ Tabela 400+ modelos | ✅ `usage_pricing.py` | ❌ Ausente |
| Cached tokens | ✅ | ✅ | ❌ |
| Dashboard visual | ✅ SaaS + self-host | ❌ CLI-only | ❌ |
| Session replays | ✅ | ❌ | ❌ |
| Multi-session metrics | ✅ | ✅ `/insights` | ❌ |
| Budget enforcement | ❌ (monitoring only) | ❌ | ✅ `max_llm_calls` |
| Integration LiteLLM | ✅ 100+ providers | ✅ Provider-agnostic | ❌ |

AgentOps usa a biblioteca **tokencost** (`model_prices.json`) como fonte de pricing,
o claude usa seu próprio sistema com múltiplas fontes (API cost, docs, override).

base_confidence: 0.5

## Conclusão

1. **claude já resolve tracking de custo** — `usage_pricing.py` calcula USD real por modelo, com cache, reasoning, e múltiplas fontes de pricing

2. **LATTE não precisa duplicar pricing** — apenas consumir os valores já disponíveis no `agent.session_estimated_cost_usd`

3. **Budget atual (`max_llm_calls`) é complementar** — pode ser estendido com `max_cost_usd` sem substituir o existente

4. **AgentOps é útil como dashboard self-host** para visualização — não substitui o budget enforcement do LATTE

5. **Heurística de ~2000 tokens/entrada em `metrics.py`** deve ser substituída pelos valores reais do claude

## Referências

- [[agentops-observability-platform]] — Wiki do AgentOps
- `agent/usage_pricing.py` — claude cost estimation engine
- `claude_state.py` — SQLite session store com cost columns
- `latte_coordination/metrics.py` — LATTE metrics (heuristic)
- `latte_coordination/orchestrator.py` — LATTE budget enforcement