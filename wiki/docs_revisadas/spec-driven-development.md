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

---

Note: The provided document is a technical specification for the development process of a project named "42_chat". It outlines a pipeline that involves brainstorming, generating plans and tasks based on specifications, human approval, and direct coordination. Additionally, it includes rules for implementation and references to canonical sources such as constitution and tech.md files in the `.github/memory/` directory.

The document also mentions that these canonical sources are referenced but not duplicated, with the source of truth being the actual file within the repository. The document concludes by suggesting how to navigate these canonical sources using a vault reference system.