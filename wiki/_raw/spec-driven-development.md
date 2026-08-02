---
resumo: "O Spec-Driven Development (SDD) é uma abordagem onde os planos e especificações definem o código, em vez disso. O processo envolve uma série de etapas no pipeline, incluindo brainstorming para specs, geração de plano arquitetônico, criação de tarefas em DAG e coordenação direta com subagentes."
---

# Spec-Driven Development (SDD)

> Specs deixam de servir ao código; código passa a servir às specs.

## Pipeline no 42_chat

1. [[projects/42_chat/skills/sdd-brainstorm|sdd-brainstorm]] — Entrevista interativa → spec.md
2. [[projects/42_chat/skills/sdd-generate-plan|sdd-generate-plan]] — Decisões arquiteturais → plan.md
3. [[projects/42_chat/skills/sdd-generate-tasks|sdd-generate-tasks]] — DAG de tasks → tasks.md
4. Aprovação humana (`Aprovado: true`)
5. **Coordenação direta** (sessão principal como Lead LATTE) — Execução paralela com subagentes via ferramenta `Agent`

## Regras

- Nunca implementar sem spec.md + plan.md aprovados
- Consultar constituição antes de qualquer código
- Validar estrutura periodicamente com `sdd-validate`

## Fontes Canônicas

As regras arquiteturais e a stack tecnológica vivem em `.github/memory/` (versionadas no repo):

| Fonte | Arquivo |
|---|---|
| Constituição (regras, portões, anti-padrões) | `.github/memory/constitution.md` |
| Stack tecnológica (linguagens, frameworks, CI) | `.github/memory/tech.md` |

> O vault referencia essas fontes, mas **não as duplica**. A fonte da verdade é o arquivo no repo.
> Para navegar: abra `.github/memory/constitution.md` e `.github/memory/tech.md` no editor.

## Relacionado

- sdd toolkit — Pipeline SDD consolidado
- [[concepts/sdd-workflow|SDD Workflow]] — Pipeline completo com exemplo real
- [[concepts/onboarding|Onboarding]] — Como começar um projeto do zero
- brain toolkit — Wiki e conhecimento

- [[concepts/sdd-workflow|SDD Workflow]] — Pipeline completo com exemplo real
- [[concepts/onboarding|Onboarding]] — Como começar
- [[concepts/wiki-model|Wiki Model]] — Knowledge management
- [[synthesis/sdd-go|SDD × Go]] — Aplicação do SDD em projetos Go
- PRD Guide — Como escrever Product Requirements Documents