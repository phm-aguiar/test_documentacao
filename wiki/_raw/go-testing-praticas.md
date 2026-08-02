---
resumo: "Go Testing é uma biblioteca de teste para o Go, que suporta várias abordagens para testes unitários, como t.Error, t.Fatal, cmp.Diff e Table-driven Tests. É recomendado usar a biblioteca padrão do Go em vez de bibliotecas de terceiros para garantir compatibilidade e consistência."
---

# Go Testing

## Quick Reference

| Pattern | Use When |
|---------|----------|
| `t.Error` | Default — report failure, keep running |
| `t.Fatal` | Setup failed or continuing is meaningless |
| `cmp.Diff` | Comparing structs, slices, maps, protos |
| Table-driven | Many cases share identical logic |
| Subtests | Need filtering, parallel execution, or naming |
| `t.Helper()` | Any test helper function (call as first statement) |
| `t.Cleanup()` | Teardown in helpers instead of defer |

## No Assertion Libraries

> **Normative**: Do not use assertion libraries. Use `cmp.Diff` for complex
> comparisons.

```go
if diff := cmp.Diff(want, got); diff != "" {
    t.Errorf("GetPost() mismatch (-want +got):\n%s", diff)
}
```

For protocol buffers, add `protocmp.Transform()` as a cmp option. Always
include the direction key `(-want +got)` in diff messages. Avoid comparing
JSON/serialized output — compare semantically instead.

> *Consulte TEST-HELPERS para detalhes.*
> custom comparison helpers or domain-specific test utilities.

## Table-Driven Tests

> See `assets/table-test-template.go` when scaffolding a new table-driven test and need the canonical struct, loop, and subtest layout.

> **Advisory**: Use table-driven tests when many cases share identical logic.

**Use table tests when:** all cases run the same code path with no conditional
setup, mocking, or assertions. A single `shouldErr` bool is acceptable.

**Don't use table tests when:** cases need complex setup, conditional mocking,
or multiple branches — write separate test functions instead.

**Key rules:**
- Use field names when cases span many lines or have same-type adjacent fields
- Include inputs in failure messages — never identify rows by index

> *Consulte TABLE-DRIVEN-TESTS para detalhes.*
> when writing table-driven tests, subtests, or parallel tests.

> **Validation**: After generating or modifying tests, run `go test -run TestXxx -v` to verify the tests compile and pass. Fix any compilation errors before proceeding.

## Test Error Semantics

> **Advisory**: Test error semantics, not error message strings.

```go
// Bad: Brittle string comparison
if err.Error() != "invalid input" { ... }

// Good: Semantic check
if !errors.Is(err, ErrInvalidInput) { ... }
```

For simple presence checks when specific semantics don't matter:

```go
if gotErr := err != nil; gotErr != tt.wantErr {
    t.Errorf("f(%v) error = %v, want error presence = %t", tt.input, err, tt.wantErr)
}
```

## Integration Testing

> *Consulte INTEGRATION para detalhes.*
> TestMain, acceptance tests, or tests that need real HTTP/RPC transports.

## Related Skills

- **Error testing**: See [[go-error-handling]] when testing error semantics with `errors.Is`/`errors.As` or sentinel errors
- **Interface mocking**: See [[go-interfaces]] when creating test doubles by implementing interfaces at the consumer side
- **Naming test functions**: See [[go-naming]] when naming test functions, subtests, or test helper utilities
- **Linter integration**: See [[go-linting]] when running linters alongside tests in CI or pre-commit hooks

## Ver Também

- [[go-style-guide|Go Style Guide]] — Catálogo completo de tópicos Go
- [[go-error-handling|Error Handling]]
- [[go-interfaces|Interfaces]]
- [[go-linting|Linting]]
- [[go-naming|Naming]]

## See Also
- Go Unit Tests — Unit testing patterns and practices