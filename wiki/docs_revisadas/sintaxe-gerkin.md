# Gherkin Syntax Reference

## Keywords

| Keyword | Purpose |
|---|---|
| `Funcionalidade:` | Name of the functionality being tested |
| `Cenario:` | A specific test scenario |
| `Dado` | Pre-condition / context |
| `Quando` | User/system action |
| `Entao` | Expected result |
| `E` | Conjunction (adds more steps) |
| `Mas` | Negative conjunction |
| `Background` | Common steps for all scenarios |
| `Esquema do Cenario:` | Parameterized scenario with a table |
| `Exemplos:` | Data table for Esquema do Cenario |

## Language
Use `# language: pt` for Portuguese. Gherkin supports 70+ languages.

## Minimum Structure

```gherkin
# language: pt
Funcionalidade: Nome
  Descricao opcional

  Cenario: Nome do cenario
    Dado contexto
    Quando acao
    Entao resultado
```

---

This document has been automatically generated from the provided text. It preserves all technical information while ensuring consistency and readability in GitHub Markdown format.