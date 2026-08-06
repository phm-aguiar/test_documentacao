# QA & BDD no Framework SDD

> *Qualidade não é uma etapa final — é o fio condutor que conecta a especificação à implementação. No SDD, QA é embedded no pipeline, não um checkpoint externo.*

## Como BDD e TDD se Complementam

| Aspecto | BDD (Behavior-Driven Development) | TDD (Test-Driven Development) |
|---------|-----------------------------------|-------------------------------|
| **Foco** | Comportamento do sistema do ponto de vista do negócio | Design e corretude do código |
| **Linguagem** | Gherkin (Given/When/Then) — legível por stakeholders | Linguagem de programação (assertivas, mocks) |
| **Quando** | Durante a especificação (pré-código) | Durante a implementação (pré-código) |
| **Quem escreve** | Product Owners, Devs, QA juntos | Desenvolvedores |
| **Output** | Arquivos `.feature` com cenários de aceitação | Testes unitários (`_test.go`, `*.spec.ts`) |
| **Ferramentas** | Cucumber, Playwright BDD, Behave | Go test, Jest, Vitest, pytest |
| **Valida** | "O sistema faz o que o negócio espera?" | "O código faz o que o desenvolvedor espera?" |

**Como se complementam no SDD:**

```
BDD (especificação) ──define o "o quê"──> TDD (implementação)
                                              │
                    TDD (implementação) ──valida o "como"──> Código final
                                              │
                    BDD (validação QA) ──verifica o "o quê"──> Código final
```

- **BDD responde** "qual comportamento o sistema deve ter?" — Cenários Gherkin na spec.
- **TDD responde** "como implementar esse comportamento corretamente?" — Testes unitários.
- **QA une ambos**: usa os cenários BDD como entrada e executa tanto os testes BDD (Cucumber/Playwright BDD) quanto os testes TDD (unitários) na validação.

## Quando Usar Gherkin vs Cucumber vs Playwright BDD

| Ferramenta | Propósito | Quando usar | Quando **não** usar |
|------------|-----------|-------------|---------------------|
| **Gherkin** | Linguagem de especificação (.feature files) | Escrever cenários de comportamento legíveis por stakeholders. Sempre que houver uma spec. | Para testes puramente técnicos (ex: validar algoritmo interno). |
| **Cucumber** | Runner BDD clássico (step definitions + Gherkin) | Equipes que querem BDD tradicional com suporte multi-linguagem (JS, Java, Ruby, Go). Cenários de aceitação em projetos não-Playwright. | Testes E2E que já usam Playwright (Playwright BDD é mais integrado). Projetos que só precisam de testes unitários. |
| **Playwright BDD** | BDD integrado ao Playwright Test | Testes E2E e de componentes que precisam de browser real. Quando a stack já usa Playwright. Cenários que envolvem interação com UI. | Testes puramente unitários (sem UI). Cenários que não precisam de browser (use Cucumber puro + step definitions leves). |

### Regra prática para o framework SDD:

```
A spec usa Gherkin?  ──Sim──>  O cenário precisa de browser?
                                    ├── Sim → Playwright BDD
                                    └── Não → Cucumber

                          ──Não──>  Testes unitários (TDD puro, sem BDD)
```

## Como as Skills do Agent-QA Usarão Essas Referências

O **agent-qa** (spec 007) é um agente Claude com persona fixa e **skills de teste plugáveis por stack**, injetadas pelo orchestrator. As referências em `wiki/references/` servem como fonte canônica de conhecimento para essas skills:

### Skill 1: `gherkin-scenarios` (futura)

- **O quê faz:** Escreve cenários Gherkin a partir da spec (arquivos `.feature`).
- **Referências usadas:**
  - [[bdd-specification-process]] — Para entender a estrutura de cenários e como derivá-los da spec.
  - [[gherkin-syntax]] — Consulta sintática durante a geração dos `.feature` files.
  - [[gherkin-best-practices]] — Para aplicar boas práticas e evitar anti-patterns na geração.
  - [[gherkin-examples]] — Templates reais para basear a geração.

### Skill 2: `cucumber-step-defs` (futura)

- **O quê faz:** Implementa step definitions para os cenários Gherkin usando Cucumber.
- **Referências usadas:**
  - [[cucumber-basics]] — Para implementar step definitions, hooks, World context, Data Tables.
  - [[gherkin-syntax]] — Para garantir que os passos correspondem à sintaxe do `.feature`.

### Skill 3: `playwright-bdd-runner` (futura)

- **O quê faz:** Executa cenários BDD que exigem interação com browser, usando Playwright BDD.
- **Referências usadas:**
  - [[playwright-bdd]] — Guia completo de instalação, configuração, fixtures, POM e execução.
  - [[gherkin-best-practices]] — Boas práticas de cenários para E2E.

### Skill 4: `local-test-runner` (futura)

- **O quê faz:** Executa testes unitários e lint, mede cobertura.
- **Referências usadas:** Nenhuma diretamente — depende da stack (Go, Node, etc.).

### Modo "força bruta" (sem skills injetadas)

- Se o orchestrator spawnar o agent-qa sem skills específicas, ele opera em modo reduzido:
  - Executa comandos padrão da stack (`go test ./...`, `go vet`, `go test -cover`).
  - Não gera cenários Gherkin — apenas testes unitários básicos.
  - Reporta DONE com cobertura real e nota explicativa.
  - Referências não são consultadas — QA opera com conhecimento embutido na persona.

### Ciclo de consulta das referências:

```
1. QA recebe contexto (spec + código + skills)
2. QA lê a spec → identifica cenários BDD → consulta:
   ├── bdd-specification-process (se precisar relembrar estrutura)
   ├── gherkin-syntax (se precisar de sintaxe específica)
   └── gherkin-examples (se precisar de template)
3. QA escreve .feature files
4. QA implementa step definitions → consulta:
   ├── cucumber-basics (se for Cucumber)
   └── playwright-bdd (se for Playwright)
5. QA executa testes, lint, cobertura
6. QA formata evidência → reporta DONE/REJECTED/BLOCKED
```

## Notas Técnicas

- **Todas as referências** em `wiki/references/` estão no formato wikilinks do Obsidian e são interligadas.
- O agent-qa **nunca infere** comportamento ambíguo — reporta BLOCKED.
- Skills são **trilhos, não jaulas**: se a skill não cobre, QA reporta BLOCKED, não improvisa.
- O agent-qa **não tem acesso web** — apenas terminal + file. As referências do vault são o conhecimento máximo disponível.

---

## Ver Também

- BDD Specification Process — Metodologia e fluxo completo
- Gherkin Syntax — Sintaxe de referência
- Gherkin Best Practices — Boas práticas e anti-patterns
- Gherkin Examples — Exemplos reais
- Cucumber Basics — Step definitions e hooks
- Playwright BDD — Testes E2E com browser
- TDD Methodology — Red-Green-Refactor e FIRST
- Recipe Step Executor — Executor de workflows Python

```yaml
# Example of YAML frontmatter for the document
---
title: QA & BDD no Framework SDD
date: 2023-10-05
tags:
  - qa
  - bdd
  - sdd
  - documentation
---

```

```markdown
# QA & BDD no Framework SDD

> *Qualidade não é uma etapa final — é o fio condutor que conecta a especificação à implementação. No SDD, QA é embedded no pipeline, não um checkpoint externo.*

## Como BDD e TDD se Complementam

| Aspecto | BDD (Behavior-Driven Development) | TDD (Test-Driven Development) |
|---------|-----------------------------------|-------------------------------|
| **Foco** | Comportamento do sistema do ponto de vista do negócio | Design e corretude do código |
| **Linguagem** | Gherkin (Given/When/Then) — legível por stakeholders | Linguagem de programação (assertivas, mocks) |
| **Quando** | Durante a especificação (pré-código) | Durante a implementação (pré-código) |
| **Quem escreve** | Product Owners, Devs, QA juntos | Desenvolvedores |
| **Output** | Arquivos `.feature` com cenários de aceitação | Testes unitários (`_test.go`, `*.spec.ts`) |
| **Ferramentas** | Cucumber, Playwright BDD, Behave | Go test, Jest, Vitest, pytest |
| **Valida** | "O sistema faz o que o negócio espera?" | "O código faz o que o desenvolvedor espera?" |

**Como se complementam no SDD:**

```
BDD (especificação) ──define o "o quê"──> TDD (implementação)
                                              │
                    TDD (implementação) ──valida o "como"──> Código final
                                              │
                    BDD (validação QA) ──verifica o "o quê"──> Código final
```

- **BDD responde** "qual comportamento o sistema deve ter?" — Cenários Gherkin na spec.
- **TDD responde** "como implementar esse comportamento corretamente?" — Testes unitários.
- **QA une ambos**: usa os cenários BDD como entrada e executa tanto os testes BDD (Cucumber/Playwright BDD) quanto os testes TDD (unitários) na validação.

## Quando Usar Gherkin vs Cucumber vs Playwright BDD

| Ferramenta | Propósito | Quando usar | Quando **não** usar |
|------------|-----------|-------------|---------------------|
| **Gherkin** | Linguagem de especificação (.feature files) | Escrever cenários de comportamento legíveis por stakeholders. Sempre que houver uma spec. | Para testes puramente técnicos (ex: validar algoritmo interno). |
| **Cucumber** | Runner BDD clássico (step definitions + Gherkin) | Equipes que querem BDD tradicional com suporte multi-linguagem (JS, Java, Ruby, Go). Cenários de aceitação em projetos não-Playwright. | Testes E2E que já usam Playwright (Playwright BDD é mais integrado). Projetos que só precisam de testes unitários. |
| **Playwright BDD** | BDD integrado ao Playwright Test | Testes E2E e de componentes que precisam de browser real. Quando a stack já usa Playwright. Cenários que envolvem interação com UI. | Testes puramente unitários (sem UI). Cenários que não precisam de browser (use Cucumber puro + step definitions leves). |

### Regra prática para o framework SDD:

```
A spec usa Gherkin?  ──Sim──>  O cenário precisa de browser?
                                    ├── Sim → Playwright BDD
                                    └── Não → Cucumber

                          ──Não──>  Testes unitários (TDD puro, sem BDD)
```

## Como as Skills do Agent-QA Usarão Essas Referências

O **agent-qa** (spec 007) é um agente Claude com persona fixa e **skills de teste plugáveis por stack**, injetadas pelo orchestrator. As referências em `wiki/references/` servem como fonte canônica de conhecimento para essas skills:

### Skill 1: `gherkin-scenarios` (futura)

- **O quê faz:** Escreve cenários Gherkin a partir da spec (arquivos `.feature`).
- **Referências usadas:**
  - [[bdd-specification-process]] — Para entender a estrutura de cenários e como derivá-los da spec.
  - [[gherkin-syntax]] — Consulta sintática durante a geração dos `.feature` files.
  - [[gherkin-best-practices]] — Para aplicar boas práticas e evitar anti-patterns na geração.
  - [[gherkin-examples]] — Templates reais para basear a geração.

### Skill 2: `cucumber-step-defs` (futura)

- **O quê faz:** Implementa step definitions para os cenários Gherkin usando Cucumber.
- **Referências usadas:**
  - [[cucumber-basics]] — Para implementar step definitions, hooks, World context, Data Tables.
  - [[gherkin-syntax]] — Para garantir que os passos correspondem à sintaxe do `.feature`.

### Skill 3: `playwright-bdd-runner` (futura)

- **O quê faz:** Executa cenários BDD que exigem interação com browser, usando Playwright BDD.
- **Referências usadas:**
  - [[playwright-bdd]] — Guia completo de instalação, configuração, fixtures, POM e execução.
  - [[gherkin-best-practices]] — Boas práticas de cenários para E2E.

### Skill 4: `local-test-runner` (futura)

- **O quê faz:** Executa testes unitários e lint, mede cobertura.
- **Referências usadas:** Nenhuma diretamente — depende da stack (Go, Node, etc.).

### Modo "força bruta" (sem skills injetadas)

- Se o orchestrator spawnar o agent-qa sem skills específicas, ele opera em modo reduzido:
  - Executa comandos padrão da stack (`go test ./...`, `go vet`, `go test -cover`).
  - Não gera cenários Gherkin — apenas testes unitários básicos.
  - Reporta DONE com cobertura real e nota explicativa.
  - Referências não são consultadas — QA opera com conhecimento embutido na persona.

### Ciclo de consulta das referências:

```
1. QA recebe contexto (spec + código + skills)
2. QA lê a spec → identifica cenários BDD → consulta:
   ├── bdd-specification-process (se precisar relembrar estrutura)
   ├── gherkin-syntax (se precisar de sintaxe específica)
   └── gherkin-examples (se precisar de template)
3. QA escreve .feature files
4. QA implementa step definitions → consulta:
   ├── cucumber-basics (se for Cucumber)
   └── playwright-bdd (se for Playwright)
5. QA executa testes, lint, cobertura
6. QA formata evidência → reporta DONE/REJECTED/BLOCKED
```

## Notas Técnicas

- **Todas as referências** em `wiki/references/` estão no formato wikilinks do Obsidian e são interligadas.
- O agent-qa **nunca infere** comportamento ambíguo — reporta BLOCKED.
- Skills são **trilhos, não jaulas**: se a skill não cobre, QA reporta BLOCKED, não improvisa.
- O agent-qa **não tem acesso web** — apenas terminal + file. As referências do vault são o conhecimento máximo disponível.

---

## Ver Também

- BDD Specification Process — Metodologia e fluxo completo
- Gherkin Syntax — Sintaxe de referência
- Gherkin Best Practices — Boas práticas e anti-patterns
- Gherkin Examples — Exemplos reais
- Cucumber Basics — Step definitions e hooks
- Playwright BDD — Testes E2E com browser
- TDD Methodology — Red-Green-Refactor e FIRST
- Recipe Step Executor — Executor de workflows Python

```yaml
# Example of YAML frontmatter for the document
---
title: QA & BDD no Framework SDD
date: 2023-10-05
tags:
  - qa
  - bdd
  - sdd
  - documentation
---

```

```markdown
# QA & BDD no Framework SDD

> *Qualidade não é uma etapa final — é o fio condutor que conecta a especificação à implementação. No SDD, QA é embedded no pipeline, não um checkpoint externo.*

## Como BDD e TDD se Complementam

| Aspecto | BDD (Behavior-Driven Development) | TDD (Test-Driven Development) |
|---------|-----------------------------------|-------------------------------|
| **Foco** | Comportamento do sistema do ponto de vista do negócio | Design e corretude do código |
| **Linguagem** | Gherkin (Given/When/Then) — legível por stakeholders | Linguagem de programação (assertivas, mocks) |
| **Quando** | Durante a especificação (pré-código) | Durante a implementação (pré-código) |
| **Quem escreve** | Product Owners, Devs, QA juntos | Desenvolvedores |
| **Output** | Arquivos `.feature` com cenários de aceitação | Testes unitários (`_test.go`, `*.spec.ts`) |
| **Ferramentas** | Cucumber, Playwright BDD, Behave | Go test, Jest, Vitest, pytest |
| **Valida** | "O sistema faz o que o negócio