# A-MapReduce — Executing Wide Search via Agentic MapReduce

> Framework MapReduce com memória experiencial. Base para Feature 002.

## Resumo

Framework multi-agent inspired by MapReduce for **wide search** (horizontal search) tasks. The manager agent decomposes tasks into matrix + template + batching strategy. Search agents execute batches in parallel. The differentiator is the **experiential memory**: accumulated hints from past executions, with retrieval by similarity, scoring with feedback, and periodic distillation.

## Componentes Centrais

<table>
  <thead>
    <tr>
      <th>Componente</th>
      <th>Função</th>
      <th>Aplicação no 42_Framework</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Task matrix + batching</b></td>
      <td>Decomposição adaptativa de queries</td>
      <td>Não aplicável diretamente (domínio de web search)</td>
    </tr>
    <tr>
      <td><b>Experiential memory</b></td>
      <td>Hints cross-task com scores</td>
      <td>Feature 002: índice semântico da wiki</td>
    </tr>
    <tr>
      <td><b>Hint scoring</b></td>
      <td>Utility signal → score update</td>
      <td>Feature 002 M2.3: feedback loop com métricas LATTE</td>
    </tr>
    <tr>
      <td><b>Distillation Fψ</b></td>
      <td>Consolida hints, remove redundância</td>
      <td>Feature 002 M2.4: clusterização + chunks canônicos</td>
    </tr>
    <tr>
      <td><b>Query-conditioned retrieval</b></td>
      <td>Embedding da query → top-k hints</td>
      <td>Feature 002 M2.2: search_similar() por cosseno</td>
    </tr>
  </tbody>
</table>

## Resultados Reportados

- **+5.15pp Item F1** vs baselines (OpenAI o3, Gemini 2.5 Pro)
- **-34.7% runtime** vs variante sem memória
- **-42.8% custo** ($1.05 → $0.60)
- Pareto frontier em cost-performance

## Aplicação no 42_Framework

Implemented as **[[projects/42_Framework/features/002-experiential-memory|Feature 002: Wiki Experiential Memory]]** — semantic indexing of the wiki with embeddings (all-MiniLM-L6-v2), contextual retrieval, hint scoring with feedback loop, and periodic distillation.

### Módulos

- `chunker.py`: Breaks docs into sections by ## headings
- `store.py`: SQLite schema (chunks + embeddings BLOB)
- `search.py`: Cosine similarity top-k
- `scoring.py`: update_score, get_top_hints
- `feedback.py`: Utility signal → delta
- `decay.py`: Score decay por inatividade
- `cluster.py`: KMeans/fallback guloso
- `distill.py`: Generation of canonical chunks via LLM
- `summarizer.py`: Auto-summary of papers in _raw/

### Métricas Reais

- **234 docs, 1918 chunks, 7.2 MB**
- **Query: 312ms, Index: 86s**
- **Cobertura: 100%**
- **Scores: 0.10 ~ 0.81**