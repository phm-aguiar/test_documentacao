---
resumo: "A documentação em Go deve ser clara e completa, utilizando normas específicas como frases completas, capitalização adequada e marcação de campos opcionais. A documentação deve focar em comportamentos não óbvios e incluir informações sobre parâmetros, contextos, concorrência, limpeza de recursos e erros."
---

# Go Documentation


## Comment Sentences

> **Normative**: Documentation comments must be complete sentences.

- Capitalize the first word, end with punctuation
- Exception: may begin with uncapitalized identifier if clear
- End-of-line comments for struct fields can be phrases

## Struct Documentation

Group fields with section comments. Mark optional fields with defaults:

```go
type Options struct {
    // General setup:
    Name  string
    Group *FooGroup

    // Customization:
    LargeGroupThreshold int // optional; default: 10
}
```

## What to Document

> **Advisory**: Document non-obvious behavior, not obvious behavior.

| Topic | Document when... | Skip when... |
|-------|-----------------|--------------|
| Parameters | Non-obvious behavior, edge cases | Restates the type signature |
| Contexts | Behavior differs from standard cancellation | Standard `ctx.Err()` return |
| Concurrency | Ambiguous thread safety (e.g., read that mutates) | Read-only is safe, mutation is unsafe |
| Cleanup | Always document resource release | — |
| Errors | Sentinel values, error types (use `*PathError`) | — |
| Named results | Multiple params of same type, action-oriented names | Type alone is clear enough |

Key principles:

- Context cancellation returning `ctx.Err()` is implied — don't restate it
- Read-only ops are assumed thread-safe; mutations assumed unsafe — don't restate
- Always document cleanup requirements (e.g., `Call Stop to release resources`)
- Use pointer in error type docs (`*PathError`) for correct `errors.Is`/`errors.As`
- Don't name results just to enable naked returns — clarity > brevity

> *Consulte CONVENTIONS para detalhes.*

## Godoc Formatting

> *Consulte FORMATTING para detalhes.*

## Related Skills

- **Naming conventions**: See [[go-naming]] when choosing names for the identifiers your doc comments describe
- **Testing examples**: See [[go-testing]] when writing runnable `Example` test functions that appear in godoc
- **Linting enforcement**: See [[go-linting]] when using revive or other linters to enforce doc comment presence
- **Style principles**: See [[go-style-core]] when balancing documentation verbosity against clarity and concision

## Ver Também

- [[go-style-guide|Go Style Guide]] — Catálogo completo de tópicos Go
- [[go-linting|Linting]]
- [[go-naming|Naming]]
- [[go-style-core|Style Core]]
- [[go-testing|Testing]]