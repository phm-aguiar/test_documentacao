```markdown
---
title: Tier System para Commits
---

# Tier System para Commits

Referência para o `git-conventional-commit`. Absorvido de `dev-git-commit-message` (AI-Agents-public).

## Propósito

Nem todo commit merece o mesmo nível de detalhe. O tier system ajusta o formato da mensagem conforme a criticalidade da mudança.

## Os Três Tiers

### Tier 1: Commits Críticos (feat, fix, perf, security)

**Requer:** Documentação detalhada com declaração de impacto.

**Formato:**
```markdown
<tipo>: <título curto> (max 50 chars)

<tipo>:
 - <item 1>
 - <item 2>
 - <item 3

Impacto: <descrição do benefício ou risco para o usuário>

Arquivos afetados:
- path/to/file1
- path/to/file2
```

**Por quê:** Features, fixes e mudanças de performance afetam usuários diretamente e precisam de documentação completa pra referência futura e geração de changelog.

### Tier 2: Commits Padrão (refactor, test, build, ci)

**Requer:** Contexto breve e lista de arquivos.

**Formato:**
```markdown
<tipo>: <título curto> (max 72 chars)

<tipo>:
 - <item 1>

Breve explicação do que mudou e por quê (1-2 frases).

Arquivos: path/to/file1, path/to/file2
```

**Por quê:** Melhorias internas precisam de contexto pra manutenibilidade mas não exigem documentação extensa.

### Tier 3: Commits Menores (docs, style, chore)

**Requer:** Linha de título, corpo opcional.

**Formato:**
```markdown
<tipo>: <título curto> (max 72 chars)

[Opcional: contexto adicional se útil]
```

**Por quê:** Documentação e manutenção de rotina são auto-explicativas pelo diff; mensagens verbosas adicionam ruído.

## Regras de Detecção de Tipo

### feat Detection
- Arquivos novos em `specs/features/`, `.claude/skills/`, `.claude/agents/`
- Novas funções/types exportados
- Threshold: 20+ linhas adicionadas geralmente indica feature

### fix Detection
- Correções de bugs
- Adições de validação/error handling
- Palavras-chave: "bug", "fix", "corrige", "resolve"

### refactor Detection
- Mudanças balanceadas (adições ≈ deleções)
- Renomeação/movimentação de funções
- Sem features novas ou fixes
- Palavras-chave: "extrai", "move", "renomeia", "simplifica"

### docs Detection
- Apenas arquivos `.md`, `README`, `AGENTS.md`
- Mudanças puramente de documentação (sem código)

### test Detection
- Arquivos `*_test.go`, `*_test.py`
- Frameworks de teste: `TestXxx`, `func Test`

### chore Detection
- Dependências (`go.mod`, `go.sum`)
- Config (`.gitignore`, CI, symlinks)
- Palavras-chave: "deps", "upgrade", "bump", "cleanup"

### style Detection
- Formatação apenas (gofmt, goimports)
- Whitespace-only changes

## Tabela de Tier por Tipo

| Tipo | Tier |
|---|---|
| feat | 1 |
| fix | 1 |
| perf | 1 |
| security | 1 |
| refactor | 2 |
| test | 2 |
| build | 2 |
| ci | 2 |
| docs | 3 |
| style | 3 |
| chore | 3 |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       | 3  |

```

```markdown
## Tabela de Tier por Tipo

| Tipo        | Tier |
|-------------|------|
| feat        | 1   |
| fix         | 1   |
| perf        | 1   |
| security    | 1   |
| refactor    | 2  |
| test        | 2  |
| build       | 2  |
| ci          | 2  |
| docs        | 3  |
| style       | 3  |
| chore       |