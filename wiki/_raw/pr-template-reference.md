---
resumo: "O texto descreve um padrão de título para commits em repositórios versionados, utilizando uma estrutura específica que inclui o tipo do commit (feat, fix, etc.) e uma breve descrição da alteração."
---

## Title

`[type][(optional-scope)]: [imperative, single-line summary — under 80 chars]`

Type is required and must be one of: `feat`, `fix`, `chore`, `refactor`, `perf`, `docs`, `test`, `build`, `ci`, `style`, `revert`. No leading emoji on the title.

Examples:
- `feat: decouple templates from channel`
- `feat(communication-flow): in-process cache for execution rows`
- `perf: reduce render hot-path DB load with singleflight`
- `fix: stop double-dispatching on River retry after partial outbox write`
- `chore(seeds): refresh template and flow seed data`