---
resumo: "Go Generics introduz type parameters, permitindo a criação de funções e tipos genéricos que podem operar com diferentes tipos sem a necessidade de duplicação de código. Isso é útil quando múltiplos tipos compartilham lógica identica."
---

# Go Generics and Type Parameters

## Type Parameter Naming

| Name | Typical Use |
|------|-------------|
| `T` | General type parameter |
| `K` | Map key type |
| `V` | Map value type |
| `E` | Element/item type |

For complex constraints, a short descriptive name is acceptable:

```go
func Marshal[Opts encoding.MarshalOptions](v any, opts Opts) ([]byte, error)
```

## Constraint Composition

Combine constraints with `~` (underlying type) and `|` (union):

```go
type Numeric interface {
    ~int | ~int8 | ~int16 | ~int32 | ~int64 |
    ~float32 | ~float64
}

func Sum[T Numeric](vals []T) T {
    var total T
    for _, v := range vals {
        total += v
    }
    return total
}
```

Use the `constraints` package or `cmp` package (Go 1.21+) for standard constraints
like `cmp.Ordered` instead of writing your own.

> *Consulte CONSTRAINTS para detalhes.*

## Quick Reference

| Topic | Guidance |
|-------|----------|
| When to use generics | Only when multiple types share identical logic and interfaces don't suffice |
| Starting point | Write concrete code first; generalize later |
| Naming | Single uppercase letter (`T`, `K`, `V`, `E`) |
| Type aliases | Same type, alternate name; use only for migration |
| Constraint composition | Use `~` for underlying types, `|` for unions; prefer `cmp.Ordered` over custom |
| Common pitfall | Don't genericize single-use code or when interfaces suffice |

---

## Related Skills

- **Interfaces vs generics**: See [[go-interfaces]] when deciding whether an interface already models the shared behavior without generics
- **Type declarations**: See [[go-declarations]] when defining new types, type aliases, or choosing between type definitions and aliases
- **Documenting generic APIs**: See [[go-documentation]] when writing doc comments and runnable examples for generic functions
- **Naming type parameters**: See [[go-naming]] when choosing names for type parameters or constraint interfaces

## Ver Também

- [[go-style-guide|Go Style Guide]] — Catálogo completo de tópicos Go
- [[go-declarations|Declarations]]
- [[go-documentation|Documentation]]
- [[go-interfaces|Interfaces]]
- [[go-naming|Naming]]