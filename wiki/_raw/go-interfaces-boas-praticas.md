---
resumo: "Go Interfaces and Composition: Interfaces define a set of methods that a type must implement to be considered compatible. Composition is used to build complex behavior from simpler components, promoting code reusability and decoupling."
---

# Go Interfaces and Composition


## Generality: Hide Implementation, Expose Interface

If a type exists only to implement an interface with no exported methods beyond
that interface, return the interface from constructors to hide the implementation:

```go
func NewHash() hash.Hash32 {
    return &myHash{}  // unexported type
}
```

Benefits: implementation can change without affecting callers, substituting
algorithms requires only changing the constructor call.

## Type Switch

It's idiomatic to reuse the variable name (`t := t.(type)`) — the variable has
the correct type in each case branch. When a case lists multiple types
(`case int, int64:`), the variable has the interface type.

## Interface Satisfaction Checks

Use a blank identifier assignment to verify a type implements an interface at
compile time:

```go
var _ json.Marshaler = (*RawMessage)(nil)
```

This causes a compile error if `*RawMessage` doesn't implement `json.Marshaler`.

Use this pattern when:
- There are no static conversions that would verify the interface automatically
- The type must satisfy an interface for correct behavior (e.g., custom JSON
  marshaling)
- Interface changes should break compilation, not silently degrade

**Don't** add these checks for every interface — only when no other static
conversion would catch the error.

> **Validation**: After defining interfaces or implementations, run `bash scripts/check-interface-compliance.sh` to verify all concrete types have compile-time `var _ I = (*T)(nil)` checks.

## Quick Reference

| Concept | Pattern | Notes |
|---------|---------|-------|
| Consumer owns interface | Define interfaces where used | Not in the implementing package |
| Safe type assertion | `v, ok := x.(Type)` | Returns zero value + false |
| Type switch | `switch v := x.(type)` | Variable has correct type per case |
| Interface embedding | `type RW interface { Reader; Writer }` | Union of methods |
| Struct embedding | `type S struct { *T }` | Promotes T's methods |
| Interface check | `var _ I = (*T)(nil)` | Compile-time verification |
| Generality | Return interface from constructor | Hide implementation |

---

## Related Skills

- **Interface naming**: See [[go-naming]] when naming interfaces (the `-er` suffix convention) or choosing receiver names
- **Error types**: See [[go-error-handling]] when implementing the `error` interface, custom error types, or `errors.As` matching
- **Generics vs interfaces**: See [[go-generics]] when deciding whether generics are needed or an interface already suffices
- **Functional options**: See [[go-functional-options]] when using an interface-based Option pattern for flexible constructors
- **Compile-time checks**: See [[go-defensive]] when adding `var _ I = (*T)(nil)` satisfaction checks at API boundaries

## Ver Também

- [[go-style-guide|Go Style Guide]] — Catálogo completo de tópicos Go
- [[go-defensive|Defensive]]
- [[go-error-handling|Error Handling]]
- [[go-functional-options|Functional Options]]
- [[go-generics|Generics]]
- [[go-naming|Naming]]