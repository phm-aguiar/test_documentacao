---
resumo: "O contexto em Go deve ser o primeiro parâmetro de funções e é usado para propagar cancelamentos, prazos de expiração e valores entre as chamadas. É importante não criar tipos personalizados de contexto e seguir padrões como derivar contextos e verificar cancelamento."
---

# Go Context Usage

## Context as First Parameter

Functions that use a Context should accept it as their **first parameter**:

```go
func F(ctx context.Context, /* other arguments */) error
func ProcessRequest(ctx context.Context, req *Request) (*Response, error)
```

This is a strong convention in Go that makes context flow visible and consistent
across codebases.

## Don't Create Custom Context Types

Do not create custom Context types or use interfaces other than `context.Context`
in function signatures:

```go
// Bad: Custom context type
type MyContext interface {
    context.Context
    GetUserID() string
}

// Good: Use standard context.Context with value extraction
func Process(ctx context.Context) error {
    userID := GetUserID(ctx)
}
```

## Common Patterns

> *Consulte PATTERNS para detalhes.*

### Deriving Contexts

Always `defer cancel()` immediately after creating a derived context:

```go
ctx, cancel := context.WithTimeout(ctx, 5*time.Second)
defer cancel()
```

### Checking Cancellation

```go
select {
case <-ctx.Done():
    return ctx.Err()
default:
    // Do work
}
```

### Context Immutability

Contexts are immutable — it's safe to pass the same `ctx` to multiple
concurrent calls that share the same deadline and cancellation signal.

---

## Related Skills

- **Goroutine coordination**: See [[go-concurrency]] when using context for goroutine cancellation, select-based timeouts, or errgroup
- **Error handling**: See [[go-error-handling]] when deciding how to wrap or return `ctx.Err()` cancellation errors
- **Interface design**: See [[go-interfaces]] when designing APIs that accept context alongside interfaces
- **Request-scoped logging**: See [[go-logging]] when injecting loggers into context or adding request IDs to structured log output

## Ver Também

- [[go-style-guide|Go Style Guide]] — Catálogo completo de tópicos Go
- [[go-concurrency|Concurrency]]
- [[go-error-handling|Error Handling]]
- [[go-interfaces|Interfaces]]
- [[go-logging|Logging]]