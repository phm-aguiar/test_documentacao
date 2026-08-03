# Estrutura Canônica dos Artefatos SDD

> Extracted from `specs/features/002-sdd-templates/spec.md`. Updated with atomicity rules.
> This document defines the target format for each artifact.
> The refactoring tool uses these structures as a contract.

## spec.md — Functional Specification

Focus on "What" and "Why". Technology agnostic. Behavior contract.

```markdown
# spec.md: {{TÍTULO}}

## 1. Visão Geral e Intenção de Negócios
- **Funcionalidade:** {{descrição curta}}
- **Objetivo:** {{por que isso existe, valor de negócio}}

## 2. Histórias de Usuário e Comportamento (BDD)
- **Como** {{ator}}, **Quero** {{ação}}, **Para que** {{objetivo}}.
- **Cenário Principal:**
  - *Dado* que {{precondição}},
  - *Quando* {{evento}},
  - *Então* {{resultado}}.

## 3. Limites, Restrições e Não-Funcionais
- **Segurança:** {{regras de segurança}}
- **Performance:** {{SLAs, latência, throughput}}

## 4. Checklist de Ambiguidade para a IA
- [ ] {{pergunta para esclarecer — se vazio, feature está ambígua}}
```

## plan.md — Arquitetural Plan

Technical translation of the spec. Living ADR.

```markdown
# plan.md: Plano de Implementação Técnica

## 1. Metadados do Plano
- **Stack Tecnológico:** {{linguagens, frameworks, versões}}
- **Feature Fonte:** `specs/features/{{id}}-{{nome}}/spec.md`

## 2. Design de Contratos e Fronteiras (Schema-Driven)
- **Contrato:** {{modificações em contratos formais, ex: asyncapi.yaml, openapi.yaml}}
- **Geração de Código:** {{plugins/ferramentas de codegen, se aplicável}}

## 3. Decisões Arquiteturais e Justificativas
- **Decisão:** {{o que foi decidido}}
- **Alternativa Rejeitada:** {{o que foi descartado e por quê}}

## 4. Auditoria de Constituição
- [ ] {{checklist de conformidade com constitution.md}}
```

## tasks.md — Execution Matrix

Atomic, testable, and ordered steps. **Tasks in the same phase are parallelizable.**

### Atomicity Rules

1. **One action per task**: "Create X and test Y" are two separate tasks.
2. **Same phase = parallelizable**: if B depends on A, B goes to the next phase or declares `(Depende de Tnnn)`.
3. **Fixed format**: `- [ ] **Tnnn:** description (Depende de Tnnn)`.
4. **Global numbering**: T001, T002... does not reset per phase.
5. **Logical phases**: Foundation → Implementation → Validation → Documentation.
6. **Completed tasks**: mark `[x]` if already implemented.

```markdown
# tasks.md: Lista de Execução

## Fase 1: {{nome da fase}} (Paralelizável)
- [ ] **T{{nnn}}:** {{descrição da tarefa}}
- [ ] **T{{nnn}}:** {{descrição da tarefa}}

## Fase 2: {{nome da fase}} (Paralelizável)
- [ ] **T{{nnn}}:** {{descrição da tarefa}} (Depende de T{{nnn}})
- [ ] **T{{nnn}}:** {{descrição da tarefa}} (Depende de T{{nnn}})

## Fase 3: {{nome da fase}} (Paralelizável)
- [ ] **T{{nnn}}:** {{descrição da tarefa}}
```

## AGENTS.md — AI Agent Guidelines

Primary rule system. Blind obedience.

The SDD Workflow section must contain:

```markdown
## SDD Workflow

This repository uses Spec-Driven Development (SDD).
Code acts as a byproduct of definitions in `/specs`.

### Fundamental Behavior and Restrictions
- NEVER start implementation without consolidated `spec.md`, `plan.md` and `tasks.md`.
- NEVER fill in missing information; stop and require the human to resolve `{{...}}` markers.
- Strictly follow the order of `tasks.md`. Mark completed tasks with `[x]`.

### Mandatory Technologies and Standards
- Consult `.github/memory/tech.md` for homologated stack.
- Consult `.github/memory/constitution.md` for quality gates.
```

## llms.txt — LLM Navigation

Emergent specification. Out-to-in guide.

```markdown
# {{NOME_DO_PROJETO}}

> {{descrição de uma frase}}

## Repository and Specifications Navigation
- `/specs/features/`: Source of Truth (SSOT). Features modeled here before code.
- `/specs/domain-events/`: Formal contracts (AsyncAPI, OpenAPI).
- `/specs/infra/`: Generic infrastructure requirements.
- `.github/memory/constitution.md`: Inviable principles.
- `.github/memory/tech.md`: Homologated stack.

## Code Layers (Derived)
- {{estrutura de diretórios do projeto e propósito de cada camada}}

## Additional Links and Rules
- [Code Constitution](.github/memory/constitution.md)
- [Technical Stack](.github/memory/tech.md)
```