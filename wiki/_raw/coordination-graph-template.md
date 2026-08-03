# Coordination Graph — Feature `{{FEATURE_ID}}`

> **Gerado em:** {{DATE}}
> **Feature ID:** `{{FEATURE_ID}}`
> **Lead:** `{{LEAD_AGENT}}`
> **Workers:** {{WORKER_LIST}}
> **Total de nós:** {{TOTAL_NODES}} | **Total de arestas:** {{TOTAL_EDGES}}
> **Rounds executados:** {{TOTAL_ROUNDS}} / {{MAX_ROUNDS}} | **Taxa de conclusão:** {{COMPLETION_RATE}}%


## 📋 Tabela de Tasks

| Task ID | Agent | Status | Dependências | Rounds Ativos |
|---------|-------|--------|--------------|---------------|
{{#each nodes}}
| `{{id}}` | {{agent}} | {{status_icon}} {{status}} | {{deps}} | {{active_rounds}} |
{{/each}}
| *(fim da tabela)* | — | — | — | — |



## 📊 Métricas

### Operadores Utilizados

| Operador | Contagem | Descrição |
|----------|----------|-----------|
| Discover | {{DISCOVER_COUNT}} | Criar nova task no grafo |
| Assign | {{ASSIGN_COUNT}} | Atribuir task a Worker |
| Claim | {{CLAIM_COUNT}} | Worker reivindica task do frontier |
| Complete | {{COMPLETE_COUNT}} | Worker conclui task com sucesso |
| Release | {{RELEASE_COUNT}} | Devolver task ao pool (straggler) |
| Close | {{CLOSE_COUNT}} | Lead força done em task concluída |
| Verify | {{VERIFY_COUNT}} | Spawnar verificação de qualidade |

### Distribuição de Status Final

| Status | Contagem | % do Total |
|--------|----------|------------|
| ⏳ pending | {{PENDING_COUNT}} | {{PENDING_PCT}}% |
| 📋 assigned | {{ASSIGNED_COUNT}} | {{ASSIGNED_PCT}}% |
| 🔄 in_progress | {{IN_PROGRESS_COUNT}} | {{IN_PROGRESS_PCT}}% |
| ✅ done | {{DONE_COUNT}} | {{DONE_PCT}}% |
| ❌ released | {{RELEASED_COUNT}} | {{RELEASED_PCT}}% |
| 🔍 verified | {{VERIFIED_COUNT}} | {{VERIFIED_PCT}}% |

### Métricas de Eficiência

| Métrica | Valor | Descrição |
|---------|-------|-----------|
| Overwrite | {{OVERWRITE_COUNT}} | Operações que sobrescreveram estado anterior sem progresso |
| Wasted | {{WASTED_COUNT}} | Rounds onde nenhuma task avançou de status |
| Idle | {{IDLE_COUNT}} | Workers que ficaram ociosos (sem tasks disponíveis no frontier) |
| Total de ações | {{TOTAL_ACTIONS}} | Soma de todas as operações registradas no histórico |
| Taxa de conclusão | {{COMPLETION_RATE}}% | (done + verified) / total_nodes × 100 |



## 📖 Legenda de Status (Referência Rápida)

- ⏳ **pending** — Task criada, aguardando atribuição ou claim
- 📋 **assigned** — Task atribuída a um Worker, execução ainda não iniciada
- 🔄 **in_progress** — Worker está ativamente executando a task
- ✅ **done** — Worker concluiu a task com sucesso
- ❌ **released** — Task devolvida ao pool (straggler, timeout ou desistência)
- 🔍 **verified** — Task passou por verificação adicional de qualidade



*Template para `coordination-graph.md` — gerado pelo módulo `graph_persistence.py` do LATTE Coordination Engine.*
*Referência: `wiki/references/toolkits/sdd/coordination-graph-template.md`*