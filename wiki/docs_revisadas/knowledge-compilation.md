# Wiki Model — Knowledge Management do Framework

> O framework SDD autônomo não só implementa código — ele **compila conhecimento**.
> O vault Obsidian (`wiki/`) é a memória de longo prazo do framework. Sem ele, cada
> sessão começa do zero.

## Por que um wiki?

Agentes de IA sofrem de **amnésia cross-sessão**. O que foi decidido na feature 004
não está disponível na feature 007. O histórico de chat é volátil. A memória do
claude Agent (Honcho) é boa para preferências, mas não para conhecimento estruturado.

O modelo wiki resolve isso com **compilação, não recuperação**:

<table>
  <thead>
    <tr>
      <th>Abordagem</th>
      <th>Como funciona</th>
      <th>Problema</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Recuperação</b> (chat history)</td>
      <td>Busca no histórico quando perguntado</td>
      <td>Depende de saber a pergunta certa. Contexto se perde com o tempo</td>
    </tr>
    <tr>
      <td><b>Compilação</b> (wiki)</td>
      <td>Conhecimento é destilado e interligado proativamente</td>
      <td>Custa tokens no momento da escrita, mas economiza em todas as sessões futuras</td>
    </tr>
  </tbody>
</table>

**Exemplo concreto:** Quando implementamos a feature 006 (agent-dev), o vault ganhou:
- `projects/42_chat/features/feature-006-agent-dev.md` — spec, plan, tasks, ADRs
- `concepts/sdd-workflow.md` — atualizado com exemplo real
- `log.md` — registro temporal

Na feature 007 (agent-qa), o agente **já sabe** que o agent-dev é leaf, que skills
são plugáveis, que o contrato é DONE/FAIL/BLOCKED. Não precisa re-derivar nada.

## As 3 Camadas

O modelo é baseado no [LLM Wiki](https://github.com/karpathy/llm-wiki) de Andrej Karpathy:

```
Layer 1: Raw Sources (imutável)
  ↓
Layer 2: Wiki (compilado, interligado)
  ↓
Layer 3: Schema (regras de como compilar)
```

### Layer 1: Raw Sources
Os artefatos do framework: `spec.md`, `plan.md`, `tasks.md`, `AGENT.md`, `constitution.md`.
São a "fonte da verdade" — nunca modificados pelo sistema wiki.

### Layer 2: Wiki Compilado
O vault Obsidian (`wiki/`) versionado no repo. Cada página tem:
- Frontmatter YAML (title, category, tags, sources, timestamps)
- `wikilinks` conectando conceitos relacionados
- Provenance: cada claim rastreável a uma source

### Layer 3: Schema
As skills em `.claude/skills/wiki/` que governam COMO o wiki é mantido:
- `wiki-ingest` — destila sources em páginas
- `wiki-lint` — audita saúde do vault
- `wiki-query` — busca híbrida (lex + vec)
- `wiki-capture` — salva conversa atual
- `cross-linker` — descobre links faltantes

## O que ganhamos

### 1. Memória cross-sessão
Cada feature implementada enriquece o vault. Features futuras herdam esse conhecimento.
O agente não precisa re-descobrir que "skills são trilhos, não jaulas" — está no wiki.

### 2. Rastreabilidade
Toda decisão arquitetural (ADR) está linkada à feature que a motivou.
`wikilinks` formam um grafo navegável de decisões.

### 3. Onboarding zero-atrito
Um novo colaborador abre `wiki/index.md` e navega:
`concepts/sdd-workflow` → `concepts/onboarding` → `concepts/constitution`
Em 10 minutos entende o framework.

### 4. Auditoria automática
`wiki-lint` detecta links quebrados, páginas órfãs, contradições.
O vault se auto-corrige.

### 5. Versionamento
O vault é versionado no Git junto com o código.
Cada commit carrega specs + conhecimento compilado.
Rollback de código = rollback de conhecimento.

## Quando o wiki é atualizado

O fluxo é disparado pelo **agente principal** (o que está conversando com o humano):

<table>
  <thead>
    <tr>
      <th>Gatilho</th>
      <th>O que acontece</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Feature implementada</b></td>
      <td>Cria/atualiza `projects/42_chat/features/<id>.md`</td>
    </tr>
    <tr>
      <td><b>Decisão arquitetural</b></td>
      <td>Atualiza `concepts/` relevante</td>
    </tr>
    <tr>
      <td><b>Nova regra no constitution</b></td>
      <td>Atualiza `concepts/constitution.md`</td>
    </tr>
    <tr>
      <td><b>Sessão importante</b></td>
      <td>`wiki-capture` salva a conversa</td>
    </tr>
    <tr>
      <td><b>Periodicamente</b></td>
      <td>`wiki-lint` audita saúde do vault</td>
    </tr>
  </tbody>
</table>

> **Regra constitucional:** "Vault Obsidian fiel: após qualquer mudança estrutural,
> o vault deve ser atualizado. Vault desatualizado bloqueia PR."