# Fluxo Obsidian — Integração com o Framework

> The Obsidian vault is not a standalone system — it is an **integrated subsystem** into the SDD framework lifecycle. This document explains who triggers what and when.

## Visão Geral

```
Pipeline SDD                    Subsistema Wiki
─────────────                   ────────────────
brainstorm → spec.md
     ↓
generate-plan → plan.md
     ↓
generate-tasks → tasks.md
     ↓
Sessão principal (Lead LATTE)     wiki-capture (salva sessão)
     ↓                              ↓
feature implementada ─────────→ wiki-ingest (cria/atualiza páginas)
     ↓                              ↓
sdd-validate                        ↓
     ↓                          cross-linker (descobre links faltantes)
commit + push                       ↓
     ↓                          wiki-lint (audita saúde)
     ↓                              ↓
PR merge                        wiki atualizado no repo
```

## Quem inicia o quê

The wiki subsystem is orchestrated by the **main agent** (the one that interacts with humans). It is not a separate agent — it is a set of skills that the main agent invokes.

| Operação       | Quem inicia                | Quando                                                                           |
| -------------- | -------------------------- | -------------------------------------------------------------------------------- |
| `wiki-capture` | Agente principal           | Após sessão importante (decisão arquitetural, feature complexa)                  |
| `wiki-ingest`  | Agente principal           | Após feature implementada — destila spec/plan/tasks em página wiki               |
| `cross-linker` | Agente principal           | Após múltiplos ingests — descobre `wikilinks` faltantes                |
| `wiki-lint`    | Agente principal (ou cron) | Periodicamente ou após mudanças estruturais — audita saúde                       |
| `wiki-query`   | Agente principal           | Quando precisa buscar conhecimento compilado (ex: "o que já decidimos sobre X?") |
| `wiki-status`  | Agente principal           | Para ver delta do vault (o que mudou desde última ingest)                        |

## Ciclo de Vida do Vault

### 1. Setup inicial (uma vez)
```
wiki-setup → cria estrutura de diretórios + index.md + log.md + .manifest.json
```

### 2. Ingest (por feature/sessão)
```
wiki-ingest → lê source (spec.md, plan.md, tasks.md)
           → cria/atualiza página no vault
           → registra no .manifest.json
           → atualiza index.md e log.md
```

### 3. Cross-link (após múltiplos ingests)
```
cross-linker → escaneia vault por menções não-linkadas
             → adiciona wikilinks onde faz sentido
             → sugere novas conexões
```

### 4. Lint (periódico)
```
wiki-lint → verifica broken links
          → detecta páginas órfãs
          → checa frontmatter
          → reporta contradições
          → sugere correções
```

### 5. Query (sob demanda)
```
wiki-query → busca híbrida (lexical + vetorial)
           → retorna páginas relevantes + síntese
           → modo index-only (barato) ou full-read (profundo)
```

## Integração com o Pipeline SDD

### Durante o brainstorm
- `wiki-query` busca features similares já implementadas
- Ex: "Já fizemos algum agente leaf antes?" → consulta vault

### Após feature implementada
- `wiki-ingest` cria `projects/42_chat/features/<id>.md`
- `cross-linker` conecta com features relacionadas
- `log.md` registra a operação

### Após decisão arquitetural
- `wiki-capture` salva a sessão de discussão
- `concepts/` relevante é atualizado

### Antes do commit
- `wiki-lint` valida que não há broken links
- `constitution.md` exige vault fiel (portão de qualidade #4)

### No CI/CD (futuro)
- `wiki-lint --check` como gate de PR
- Bloqueia merge se vault estiver desatualizado

## Exemplo Real: Feature 006

```
1. Feature 006 implementada (agent-dev)
2. Agente principal invoca wiki-ingest:
   - Lê specs/features/006-agent-dev/{spec,plan,tasks}.md
   - Cria wiki/projects/42_chat/features/feature-006-agent-dev.md
   - Atualiza wiki/index.md (adiciona feature 006)
   - Atualiza wiki/log.md (registra operação)

3. Agente principal invoca cross-linker:
   - Descobre que feature-006-agent-dev deve linkar para coordenação direta
   - Adiciona wikilinks bidirecionais

4. Agente principal invoca wiki-lint:
   - 18 broken links encontrados (renomeações, páginas faltantes)
   - Corrige todos

5. Vault commitado junto com o código
```

## Skills do Subsistema Wiki

The skills live in `.claude/skills/wiki/` and are invoked via `skill_view()`:

| Skill | Função | Custo |
|---|---|---|
| `wiki-ingest` | Destila sources → páginas wiki | Alto (lê sources, escreve páginas) |
| `wiki-query` | Busca conhecimento compilado | Baixo (index-only) a Médio (full-read) |
| `wiki-lint` | Audita saúde do vault | Médio (lê todas as páginas) |
| `wiki-capture` | Salva conversa atual | Médio (processa transcrição) |
| `wiki/cross-linker` | Descobre wikilinks faltantes | Médio (escaneia vault) |
| `wiki-status` | Delta do vault | Baixo (lê .manifest.json) |
| `wiki-setup` | Inicializa vault | Alto (setup único) |
| `obsidian/obsidian-markdown` | Sintaxe OFM | Baixo (referência) |
| `obsidian/obsidian-cli` | CLI do Obsidian | Baixo |
| `obsidian/defuddle` | Extrai markdown limpo | Baixo |

> **Ver skills completas:** `concepts/tech.md` lista todas as 21 skills.

## Indexação Semântica e Retrieval Contextual (Feature 002)

> The Feature 002 (Wiki Experiential Memory) introduces semantic indexing into the wiki vault, allowing the SDD pipeline to consume compiled memory intelligently during task generation and brainstorm sessions.

### 1. Fluxo de Indexação Semântica

The command `claude wiki index --full` triggers the complete indexing pipeline:

```
claude wiki index --full
  ├── 1. Coleta: lê todas as páginas do vault (wiki/**/*.md)
  ├── 2. Chunking: divide páginas em chunks semânticos (~512 tokens)
  ├── 3. Embedding: gera vetores para cada chunk (modelo configurado)
  ├── 4. Armazenamento: persiste no vector store (ChromaDB / FAISS)
  └── 5. Metadados: associa cada chunk à sua página fonte, tags e aliases
```

**Quando disparar:**
- Após `wiki-ingest` de novas features (automático ou manual)
- Após mudanças estruturais no vault (renomeações, reorganizações)
- Periodicamente (cron diário) para manter o índice sincronizado

**Custo:** Alto (lê todo o vault + gera embeddings), mas executado offline.

### 2. Retrieval Contextual

The command `claude wiki query --semantic` performs semantic search in the index:

```
claude wiki query --semantic "padrão observer em agents"
  ├── 1. Embedding da query: converte a pergunta em vetor
  ├── 2. Similaridade: busca os top-K chunks mais próximos no vector store
  ├── 3. Re-ranking: reordena por relevância contextual (lexical + semântico)
  └── 4. Síntese: retorna chunks relevantes com links para páginas fonte
```

**Modos de operação:**

| Modo | Comando | Uso |
|---|---|---|
| Index-only (barato) | `claude wiki query --semantic` | Retorna apenas referências e snippets |
| Full-read (profundo) | `claude wiki query --semantic --full` | Lê páginas completas e sintetiza resposta |
| Híbrido (default) | `claude wiki query` | Combina busca lexical + semântica |

### 3. Como o Pipeline SDD Consome o Índice

The semantic index is consumed at two critical points in the pipeline:

#### a) `generate-tasks --with-memory`

```
generate-tasks --with-memory
  ├── Lê spec.md e plan.md da feature atual
  ├── Consulta wiki (query --semantic): "features similares já implementadas"
  ├── Recupera padrões, decisões e pitfalls de features passadas
  └── Gera tasks.md com contexto histórico compilado
```

**Benefício:** Tasks geradas já incorporam lições aprendidas, evitando repetir erros e acelerando a implementação com padrões conhecidos.

#### b) `brainstorm`

```
brainstorm (sessão interativa)
  ├── Agente recebe prompt do humano
  ├── Consulta wiki (query --semantic): busca conhecimento relevante
  ├── Recupera decisões arquiteturais passadas, features relacionadas
  └── Gera spec.md informada pelo histórico do projeto
```

**Benefício:** Brainstorms são fundamentados no que já foi decidido, evitando rediscussão de tópicos resolvidos e mantendo coerência arquitetural.

### 4. Referência Cruzada — Feature 002

This section implements the requirements of **Feature 002: Wiki Experiential Memory** (`wiki/projects/42_chat/features/feature-002-sdd-templates.md`), which establishes the wiki vault as the framework's experiential memory:

- **Semantic memory:** Vector indexing for contextual retrieval
- **Procedural memory:** SDD templates that guide the pipeline
- **Episodic memory:** Session and decision logs (`wiki-capture`)

> Consult the [Feature 002](../projects/42_chat/features/feature-002-sdd-templates.md) for complete requirements and acceptance criteria.