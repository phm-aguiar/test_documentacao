# AgentOps — Observability Platform para AI Agents

**Resumo:** AgentOps é uma plataforma open-source de observabilidade para AI Agents, oferecendo recursos como gerenciamento de custos, replay de sessões, depuração e visualização de múltiplos agents. Fornecendo uma integração fácil com diversos frameworks, a plataforma permite monitorar chamadas LLM e gerar métricas detalhadas.

## Visão Geral

AgentOps é uma plataforma open-source (MIT ~13k stars) de observabilidade para AI Agents. Ajuda a construir, avaliar e monitorar agents do protótipo à produção, com foco em:

*   **LLM Cost Management** — rastreio de gastos por provider/modelo
*   **Session Replays** — grafo de execução passo-a-passo
*   **Debugging** — análise de latência, erros, loops infinitos
*   **Multi-Agent Visualization** — interações entre agents
*   **API Bill Tracking** — controle de custos reais de API

## Arquitetura

```bash
pip install agentops
```

```python
import agentops

agentops.init("<API_KEY>")    # início do programa
# ... LLM calls ...
agentops.end_session('Success')  # fim da sessão
```

Modelo: **2 linhas de código** para instrumentar qualquer agent Python. Cada LLM call é interceptada automaticamente, gerando métricas de:

*   Tokens de input/output
*   Modelo usado
*   Latência
*   Custo estimado (baseado em tabela de preços interna)
*   Tags customizadas

## Integrações

<table>
  <thead>
    <tr>
      <th>Framework</th>
      <th>Instalação</th>
      <th>Observações</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>OpenAI Agents SDK</b></td>
      <td>`pip install openai-agents`</td>
      <td>Python + TypeScript</td>
    </tr>
    <tr>
      <td><b>CrewAI</b></td>
      <td>`pip install 'crewai[agentops]'`</td>
      <td>Auto-detect via env var</td>
    </tr>
    <tr>
      <td><b>AG2 (AutoGen)</b></td>
      <td>`pip install ag2 agentops`</td>
      <td>2 linhas</td>
    </tr>
    <tr>
      <td><b>LangChain</b></td>
      <td>`pip install agentops[langchain]`</td>
      <td>Callback handler</td>
    </tr>
    <tr>
      <td><b>LlamaIndex</b></td>
      <td>`pip install llama-index-instrumentation-agentops`</td>
      <td>`set_global_handler("agentops")`</td>
    </tr>
    <tr>
      <td><b>LiteLLM</b></td>
      <td>`pip install agentops litellm`</td>
      <td>Usar `litellm.completion()`</td>
    </tr>
    <tr>
      <td><b>Anthropic</b></td>
      <td>`pip install anthropic agentops`</td>
      <td>Sync/Async/Streaming</td>
    </tr>
    <tr>
      <td><b>Mistral</b></td>
      <td>`pip install mistralai agentops`</td>
      <td>Sync/Async/Streaming</td>
    </tr>
    <tr>
      <td><b>Cohere</b></td>
      <td>`pip install cohere agentops`</td>
      <td>Sync/Stream</td>
    </tr>
    <tr>
      <td><b>Llama Stack</b></td>
      <td>`pip install llama-stack-client agentops`</td>
      <td>Cliente Python</td>
    </tr>
    <tr>
      <td><b>SwarmZero</b></td>
      <td>`pip install swarmzero agentops`</td>
      <td>Multi-agent</td>
    </tr>
    <tr>
      <td><b>Camel AI</b></td>
      <td>`pip install camel-ai agentops`</td>
      <td>ChatAgent</td>
    </tr>
  </tbody>
</table>

## Como Funciona o Cost Tracking

AgentOps usa **tabelas de preço internas** por modelo para estimar custo real:

1.  **Intercepta** cada chamada LLM via monkey-patching dos SDKs suportados
2.  **Extrai** model name, input tokens, output tokens da resposta
3.  **Calcula** custo: `input_tokens * input_price + output_tokens * output_price`
4.  **Acumula** por sessão, por modelo, por tag
5.  **Exibe** no dashboard com breakdown por sessão, custo total, custo por agente

Tabela de preços embutida (~400+ modelos conhecidos):
*   OpenAI (GPT-4o, GPT-4, GPT-3.5)
*   Anthropic (Claude 3/4 Opus, Sonnet, Haiku)
*   Google (Gemini 1.5/2.0)
*   Mistral, Cohere, e centenas de open-source via LiteLLM

## Decorators (Span Hierarchy)

```python
from agentops.sdk.decorators import session, agent, operation, task, workflow

@session          # Root span
@agent            # Agent operations
@operation/@task  # Specific operations
@workflow         # Multi-operation workflow
```

Todos suportam: input/output recording, exception handling, async/await, generators, custom attributes.

## Self-Hosting

O app AgentOps (dashboard + API backend) é open-source:
*   `app/README.md` no repositório
*   Docker Compose para deploy local
*   Alternativa ao SaaS (app.agentops.ai)

## Roadmap Relevante

<table>
  <thead>
    <tr>
      <th>Funcionalidade</th>
      <th>Status</th>
      <th>Descrição</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>LLM Cost Management</td>
      <td>✅</td>
      <td>Rastreio de gastos por provider</td>
    </tr>
    <tr>
      <td>Session Replays</td>
      <td>✅</td>
      <td>Grafo de execução</td>
    </tr>
    <tr>
      <td>Custom Eval Metrics</td>
      <td>✅</td>
      <td>Métricas customizadas</td>
    </tr>
    <tr>
      <td>API Bill Tracking</td>
      <td>✅</td>
      <td>Controle de custos reais</td>
    </tr>
    <tr>
      <td>Honeypot/Prompt Injection</td>
      <td>✅</td>
      <td>Via PromptArmor</td>
    </tr>
    <tr>
      <td>Evaluation Builder API</td>
      <td>🚧</td>
      <td>Builder de avaliações</td>
    </tr>
    <tr>
      <td>Agent Scorecards</td>
      <td>🔜</td>
      <td>Scorecards padronizados</td>
    </tr>
    <tr>
      <td>CI/CD Integration</td>
      <td>🔜</td>
      <td>Checks de regressão</td>
    </tr>
  </tbody>
</table>

## Relação com o 42_Framework

O 42_Framework tem:
*   **LATTE Hardening (Feature 005)**: Budget tracking por número de LLM calls (`max_llm_calls`), timeout, force_finalize
*   **LATTE Metrics**: Estimativa heurística de tokens (~2000 tokens/entrada de histórico)
*   **Sem custo real em dólar**: A métrica `tokens_consumed` é estimada, não real

O AgentOps complementa:
*   **Estimativa → real**: Substitui heurística por contagem real de tokens e preço por modelo
*   **Budget por call → Budget por custo real**: Adiciona budget em dólar
*   **Dashboard nativo**: Painel SaaS ou self-host com drilling por sessão
*   **Multi-provider**: LiteLLM + AgentOps cobre 100+ providers vs. suporte manual

## Referências

*   Repo: https://github.com/AgentOps-AI/agentops
*   Docs: https://docs.agentops.ai/introduction
*   Dashboard: https://app.agentops.ai
*   Integração LiteLLM: https://docs.agentops.ai/v1/integrations/litellm
*   Self-Hosting: `app/README.md` no repositório