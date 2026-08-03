# Coordination Graph — Feature `{{FEATURE_ID}}`

> **Gerado em:** {{DATE}}
> **Feature ID:** `{{FEATURE_ID}}`
> **Lead:** `{{LEAD_AGENT}}`
> **Workers:** {{WORKER_LIST}}
> **Total de nós:** {{TOTAL_NODES}} | **Total de arestas:** {{TOTAL_EDGES}}
> **Rounds executados:** {{TOTAL_ROUNDS}} / {{MAX_ROUNDS}} | **Taxa de conclusão:** {{COMPLETION_RATE}}%

## 📋 Tabela de Tasks

<table>
  <thead>
    <tr>
      <th>Task ID</th>
      <th>Agent</th>
      <th>Status</th>
      <th>Dependências</th>
      <th>Rounds Ativos</th>
    </tr>
  </thead>
  <tbody>
{{#each nodes}}
<tr>
  <td>`{{id}}`</td>
  <td>{{agent}}</td>
  <td>{{status_icon}} {{status}}</td>
  <td>{{deps}}</td>
  <td>{{active_rounds}}</td>
</tr>
{{/each}}
<tr>
  <td colspan="5">(fim da tabela)</td>
</tr>
</tbody>
</table>

## 📊 Métricas

### Operadores Utilizados

<table>
  <thead>
    <tr>
      <th>Operador</th>
      <th>Contagem</th>
      <th>Descrição</th>
    </tr>
  </thead>
  <tbody>
<tr>
  <td>Discover</td>
  <td>{{DISCOVER_COUNT}}</td>
  <td>Criar nova task no grafo</td>
</tr>
<tr>
  <td>Assign</td>
  <td>{{ASSIGN_COUNT}}</td>
  <td>Atribuir task a Worker</td>
</tr>
<tr>
  <td>Claim</td>
  <td>{{CLAIM_COUNT}}</td>
  <td>Worker reivindica task do frontier</td>
</tr>
<tr>
  <td>Complete</td>
  <td>{{COMPLETE_COUNT}}</td>
  <td>Worker conclui task com sucesso</td>
</tr>
<tr>
  <td>Release</td>
  <td>{{RELEASE_COUNT}}</td>
  <td>Devolver task ao pool (straggler)</td>
</tr>
<tr>
  <td>Close</td>
  <td>{{CLOSE_COUNT}}</td>
  <td>Lead força done em task concluída</td>
</tr>
<tr>
  <td>Verify</td>
  <td>{{VERIFY_COUNT}}</td>
  <td>Spawnar verificação de qualidade</td>
</tr>
  </tbody>
</table>

### Distribuição de Status Final

<table>
  <thead>
    <tr>
      <th>Status</th>
      <th>Contagem</th>
      <th>% do Total</th>
    </tr>
  </thead>
  <tbody>
<tr>
  <td>⏳ pending</td>
  <td>{{PENDING_COUNT}}</td>
  <td>{{PENDING_PCT}}%</td>
</tr>
<tr>
  <td>📋 assigned</td>
  <td>{{ASSIGNED_COUNT}}</td>
  <td>{{ASSIGNED_PCT}}%</td>
</tr>
<tr>
  <td>🔄 in_progress</td>
  <td>{{IN_PROGRESS_COUNT}}</td>
  <td>{{IN_PROGRESS_PCT}}%</td>
</tr>
<tr>
  <td>✅ done</td>
  <td>{{DONE_COUNT}}</td>
  <td>{{DONE_PCT}}%</td>
</tr>
<tr>
  <td>❌ released</td>
  <td>{{RELEASED_COUNT}}</td>
  <td>{{RELEASED_PCT}}%</td>
</tr>
<tr>
  <td>🔍 verified</td>
  <td>{{VERIFIED_COUNT}}</td>
  <td>{{VERIFIED_PCT}}%</td>
</tr>
  </tbody>
</table>

### Métricas de Eficiência

<table>
  <thead>
    <tr>
      <th>Métrica</th>
      <th>Valor</th>
      <th>Descrição</th>
    </tr>
  </thead>
  <tbody>
<tr>
  <td>Overwrite</td>
  <td>{{OVERWRITE_COUNT}}</td>
  <td>Operações que sobrescreveram estado anterior sem progresso</td>
</tr>
<tr>
  <td>Wasted</td>
  <td>{{WASTED_COUNT}}</td>
  <td>Rounds onde nenhuma task avançou de status</td>
</tr>
<tr>
  <td>Idle</td>
  <td>{{IDLE_COUNT}}</td>
  <td>Workers que ficaram ociosos (sem tasks disponíveis no frontier)</td>
</tr>
<tr>
  <td>Total de ações</td>
  <td>{{TOTAL_ACTIONS}}</td>
  <td>Soma de todas as operações registradas no histórico</td>
</tr>
<tr>
  <td>Taxa de conclusão</td>
  <td>{{COMPLETION_RATE}}%</td>
  <td>(done + verified) / total_nodes × 100</td>
</tr>
  </tbody>
</table>

## 📖 Legenda de Status (Referência Rápida)

- ⏳ **pending** — Task criada, aguardando atribuição ou claim
- 📋 **assigned** — Task atribuída a um Worker, execução ainda não iniciada
- 🔄 **in_progress** — Worker está ativamente executando a task
- ✅ **done** — Worker concluiu a task com sucesso
- ❌ **released** — Task devolvida ao pool (straggler, timeout ou desistência)
- 🔍 **verified** — Task passou por verificação adicional de qualidade

*Template para `coordination-graph.md` — gerado pelo módulo `graph_persistence.py` do LATTE Coordination Engine.*
*Referência: `wiki/references/toolkits/sdd/coordination-graph-template.md`*