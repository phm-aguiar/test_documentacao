---
resumo: "O Go Style Core Principles enfatiza princípios como clareza, simplicidade, concisão e manutenibilidade ao escrever código legível. Sugere evitar aninhamento profundo e usar padrões de codificação consistentes."
---

# Go Style Core Principles

## Style Principles (Priority Order)

When writing readable Go code, apply these principles in order of importance:

### Priority Order

1. **Clarity** — Can a reader understand the code without extra context?
2. **Simplicity** — Is this the simplest way to accomplish the goal?
3. **Concision** — Does every line earn its place?
4. **Maintainability** — Will this be easy to modify later?
5. **Consistency** — Does it match surrounding code and project conventions?

> *Consulte PRINCIPLES para detalhes.*

## Reduce Nesting

Handle error cases and special conditions first. Return early or continue the loop to keep the "happy path" unindented.

```go
// Bad: Deeply nested
for _, v := range data {
    if v.F1 == 1 {
        v = process(v)
        if err := v.Call(); err == nil {
            v.Send()
        } else {
            return err
        }
    } else {
        log.Printf("Invalid v: %v", v)
    }
}

// Good: Flat structure with early returns
for _, v := range data {
    if v.F1 != 1 {
        log.Printf("Invalid v: %v", v)
        continue
    }

    v = process(v)
    if err := v.Call(); err != nil {
        return err
    }
    v.Send()
}
```

### Unnecessary Else

If a variable is set in both branches of an if, use default + override pattern.

```go
// Bad: Setting in both branches
var a int
if b {
    a = 100
} else {
    a = 10
}

// Good: Default + override
a := 10
if b {
    a = 100
}
```

## Semicolons

Go's lexer automatically inserts semicolons after any line whose last token is
an identifier, literal, or one of: `break continue fallthrough return ++ -- ) }`.

This means **opening braces must be on the same line** as the control structure:

```go
// Good: brace on same line
if i < f() {
    g()
}

// Bad: brace on next line — lexer inserts semicolon after f()
if i < f()  // wrong!
{           // wrong!
    g()
}
```

Idiomatic Go only has explicit semicolons in `for` loop clauses and to separate
multiple statements on a single line.

---

## Quick Reference

| Principle | Key Question |
|-----------|--------------|
| Clarity | Can a reader understand what and why? |
| Simplicity | Is this the simplest approach? |
| Concision | Is the signal-to-noise ratio high? |
| Maintainability | Can this be safely modified later? |
| Consistency | Does this match surrounding code? |

## Related Skills

- **Naming conventions**: See [[go-naming]] when applying MixedCaps, choosing identifier names, or resolving naming debates
- **Error flow**: See [[go-error-handling]] when structuring error-first guard clauses or reducing nesting via early returns
- **Documentation**: See [[go-documentation]] when writing doc comments, named return parameters, or package-level docs
- **Linting enforcement**: See [[go-linting]] when automating style checks with golangci-lint or configuring CI
- **Code review**: See [[go-code-review]] when applying style principles during a systematic code review
- **Logging style**: See [[go-logging]] when reviewing logging practices, choosing between log and slog, or structuring log output

## Ver Também

- [[go-style-guide|Go Style Guide]] — Catálogo completo de tópicos Go
- [[go-code-review|Code Review]]
- [[go-documentation|Documentation]]
- [[go-error-handling|Error Handling]]
- [[go-linting|Linting]]
- [[go-logging|Logging]]
- [[go-naming|Naming]]