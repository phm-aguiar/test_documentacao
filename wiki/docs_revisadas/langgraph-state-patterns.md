# LangGraph in Production

> Padrões de produção para agentes stateful: StateGraph, checkpointing, human-in-the-loop e state pruning. 6 agentes em produção, lições reais.

## Resumo

Artigo de engenharia do Kalvium Labs documentando 6 agentes LangGraph em produção. Foco em: design de state schema (acumuladores vs overwrites, manter state enxuto), checkpointing (MemorySaver → SqliteSaver → PostgresSaver), human-in-the-loop (interrupt_before + update_state + resume), e armadilhas reais (state crescendo a 3MB, re-invocações duplicando acumuladores, loops infinitos sem iteration limit).

## Padrões Extraídos

<table>
  <thead>
    <tr>
      <th>Padrão</th>
      <th>Descrição</th>
      <th>Gap no 42_Framework</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>StateGraph</b></td>
      <td>Agente como DAG tipado com reducers</td>
      <td>✅ LATTE Coordination Graph</td>
    </tr>
    <tr>
      <td><b>Checkpointing</b></td>
      <td>Persistência automática por thread ID</td>
      <td>❌ G_t só em memória (ADR-002)</td>
    </tr>
    <tr>
      <td><b>Human-in-the-loop</b></td>
      <td>interrupt_before + update_state + resume</td>
      <td>⚠️ Gates manuais, não integrados ao grafo</td>
    </tr>
    <tr>
      <td><b>State pruning</b></td>
      <td>"Keep state lean — 10KB max"</td>
      <td>❌ Histórico I8 cresce sem limite</td>
    </tr>
    <tr>
      <td><b>Accumulator vs overwrite</b></td>
      <td>Annotated[list, add] vs plain types</td>
      <td>✅ Status transitions no grafo</td>
    </tr>
    <tr>
      <td><b>Iteration limits</b></td>
      <td>iteration_count >= 15 → force_finalize</td>
      <td>⚠️ Só max-rounds=40, sem force finalize</td>
    </tr>
    <tr>
      <td><b>Error recovery</b></td>
      <td>error_count + conditional routing</td>
      <td>⚠️ Só heartbeat (detecta inatividade)</td>
    </tr>
    <tr>
      <td><b>Thread IDs</b></td>
      <td>Sessões isoladas por thread_id</td>
      <td>✅ Feature ID como namespace</td>
    </tr>
  </tbody>
</table>

## Lições de Produção

1. **"State grew to 3MB per checkpoint"** — resolvido com state pruning agressivo (só IDs, não conteúdo)
2. **"Re-invocações duplicavam accumulator fields"** — resolvido passando `None` no resume
3. **"80 iterações em documento malformado"** — resolvido com `iteration_count` + force_finalize
4. **"interrupt_after vs interrupt_before"** — usar interrupt_before quando a ação precisa de aprovação
5. **"Checkpointing: 45min com LangGraph, 1 semana sem"** — persistência como diferencial competitivo

## Aplicação Potencial no 42_Framework

### Candidato a Feature 003: LangGraph Patterns

1. **Checkpointing do G_t**: persistir a cada round (SQLite, ~10KB/snapshot). Recovery de crash, resume de onde parou.
2. **Force-finalize**: em vez de abortar no max-rounds, força Close nas tasks restantes e sintetiza resultado parcial.
3. **State pruning**: histórico I8 mantém só últimos 10 rounds ativos, arquiva o resto.
4. **Human-in-the-loop formal**: modelar gates de aprovação como nós `approval_gate` no coordination graph.

### Decisão

Adiado — consolidar features 001+002 primeiro com feature real (003 de domínio), depois avaliar checkpointing/force-finalize como patches na 001.