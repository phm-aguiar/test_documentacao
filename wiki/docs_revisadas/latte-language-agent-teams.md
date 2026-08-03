# LATTE — Language Agent Teams for Task Evolution

> Coordination graph dinâmico para times de LLM. Implementado como Feature 001.

## Resumo

Framework de orquestração multi-agente onde um time de LLMs constroi e mantém coletivamente um **coordination graph** compartilhado. O grafo (DAG) codifica subtasks, dependências, atribuições de agentes e estado de progresso. Operadores de mutação (Discover, Assign, Claim, Complete, Release, Close, Verify) permitem adaptação dinâmica durante execução.

## Principais Contribuições

- **Coordination graph dinâmico**: alternativa a pipelines fixos (MetaGPT) e times descentralizados
- **7 operadores** com preconditions/postconditions formais e invariantes (DAG)
- **Heartbeat monitoring**: detecta stragglers após H=4 rounds, Release + reassign
- **Context scoping**: Workers recebem só task + outputs de dependências diretas
- **Verify seletivo**: verificação sob demanda em tasks de alto risco

## Resultados Reportados

- **-61% tokens** vs Leader-Worker (148K vs 379K)
- **-41% wall-clock** (3.5min vs 5.9min)
- **+10pp accuracy** (80% vs 70%)
- **5.3× menos overwrites**, **8.2× menos conflitos**
- **-56% straggler p95** (130s vs 294s)

## Aplicação no 42_Framework

Implementado como **[[projects/42_Framework/features/001-latte-coordination|Feature 001: LATTE Coordination]]** — substitui o DAG estático do [[concepts/sdd|orchestrator SDD]] por coordination graph dinâmico. 23 tasks, 8 módulos Python (~5500 linhas), ~40 testes.

### Módulos

<table>
  <thead>
    <tr>
      <th>Módulo</th>
      <th>Função</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>`orchestrator.py`</td>
      <td>Loop A4.5 (heartbeat → frontier → dispatch → execute → check)</td>
    </tr>
    <tr>
      <td>`heartbeat.py`</td>
      <td>Straggler detection (H=4 rounds)</td>
    </tr>
    <tr>
      <td>`frontier.py`</td>
      <td>Cálculo de F<sub>t</sub> (tasks prontas)</td>
    </tr>
    <tr>
      <td>`dispatcher.py`</td>
      <td>Spawn de Workers com context scoping</td>
    </tr>
    <tr>
      <td>`lead_operators.py`</td>
      <td>Assign, Release, Close, Verify, Discover</td>
    </tr>
    <tr>
      <td>`worker_operators.py`</td>
      <td>Claim, Complete, Discover</td>
    </tr>
    <tr>
      <td>`graph_persistence.py`</td>
      <td>Salva G_final como coordination-graph.md</td>
    </tr>
    <tr>
      <td>`metrics.py`</td>
      <td>Extrai métricas de coordenação (overwrite, waste, idle, p95)</td>
    </tr>
  </tbody>
</table>

### Bug Corrigido

`Verify(v)` não propagava dependência para nós downstream. Correção: identificar todos os dependentes de `v` e adicionar `v-verify` às suas `deps`.