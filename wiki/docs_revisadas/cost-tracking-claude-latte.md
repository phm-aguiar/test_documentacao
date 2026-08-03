# Análise de Custo de Tokens — claude + 42_Framework

## Descoberta 1: claude Já Tem Cost Tracking Embutido

O claude Agent (versão atual) **já implementa custo de tokens em USD** completo:

### `agent/usage_pricing.py`

<table>
  <thead>
    <tr>
      <th>Componente</th>
      <th>Descrição</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>PricingEntry</code></td>
      <td>input/output/cache/reasoning cost **per million tokens** + request cost</td>
    </tr>
    <tr>
      <td><code>CanonicalUsage</code></td>
      <td>input_tokens, output_tokens, cache_read/write, reasoning_tokens, request_count</td>
    </tr>
    <tr>
      <td><code>estimate_usage_cost()</code></td>
      <td>Calcula USD real: `tokens * cost_per_million / 1_000_000`</td>
    </tr>
    <tr>
      <td><code>BillingRoute</code></td>
      <td>Resolve billing model por provider (subscription, pay-per-token)</td>
    </tr>
    <tr>
      <td><code>CostResult</code></td>
      <td>amount_usd (Decimal), status (actual/estimated/included/unknown)</td>
    </tr>
  </tbody>
</table>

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

<table>
  <thead>
    <tr>
      <th>Fonte</th>
      <th>Origem</th>
      <th>Exemplo</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>provider_cost_api</code></td>
      <td>API real do provider</td>
      <td>OpenRouter /models endpoint</td>
    </tr>
    <tr>
      <td><code>provider_models_api</code></td>
      <td>Models API</td>
      <td>OpenAI list models</td>
    </tr>
    <tr>
      <td><code>official_docs_snapshot</code></td>
      <td>Docs estáticos</td>
      <td>Tabela embutida no código</td>
    </tr>
    <tr>
      <td><code>user_override</code></td>
      <td>Config do usuário</td>
      <td>Preços customizados</td>
    </tr>
    <tr>
      <td><code>custom_contract</code></td>
      <td>Contrato especial</td>
      <td>Enterprise pricing</td>
    </tr>
  </tbody>
</table>

### Display

`claude config set display.show_cost true` → status bar mostra `~$0.05` por sessão.
Slash command `/usage` → breakdown detalhado.


## Descoberta 3: AgentOps Complementa com Self-Host Dashboard

AgentOps (https://github.com/AgentOps-AI/agentops) oferece:

<table>
  <thead>
    <tr>
      <th>Funcionalidade</th>
      <th>AgentOps</th>
      <th>claude Nativo</th>
      <th>LATTE</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Token counting real</td>
      <td>✅ SDK intercepta</td>
      <td>✅ Via responses</td>
      <td>❌ Heurística</td>
    </tr>
    <tr>
      <td>Custo USD por modelo</td>
      <td>✅ Tabela 400+ modelos</td>
      <td>✅ `usage_pricing.py`</td>
      <td>❌ Ausente</td>
    </tr>
    <tr>
      <td>Cached tokens</td>
      <td>✅</td>
      <td>✅</td>
      <td>❌</td>
    </tr>
    <tr>
      <td>Dashboard visual</td>
      <td>✅ SaaS + self-host</td>
      <td>❌ CLI-only</td>
      <td>❌</td>
    </tr>
    <tr>
      <td>Session replays</td>
      <td>✅</td>
      <td>❌</td>
      <td>❌</td>
    </tr>
    <tr>
      <td>Multi-session metrics</td>
      <td>✅</td>
      <td>✅ `/insights`</td>
      <td>❌</td>
    </tr>
    <tr>
      <td>Budget enforcement</td>
      <td>❌ (monitoring only)</td>
      <td>❌</td>
      <td>✅ `max_llm_calls`</td>
    </tr>
    <tr>
      <td>Integration LiteLLM</td>
      <td>✅ 100+ providers</td>
      <td>✅ Provider-agnostic</td>
      <td>❌</td>
    </tr>
  </tbody>
</table>

AgentOps usa a biblioteca **tokencost** (`model_prices.json`) como fonte de pricing,
o claude usa seu próprio sistema com múltiplas fontes (API cost, docs, override).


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