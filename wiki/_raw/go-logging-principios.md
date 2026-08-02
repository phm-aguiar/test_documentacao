---
resumo: "O Go Logging enfatiza que os logs devem ser úteis para operadores em produção, não desenvolvedores. Sugere o uso de loggin estruturado com pares chave-valor e nomes de chaves em snake_case para diagnóstico eficiente."
---

# Go Logging

## Core Principle

Logs are for **operators**, not developers. Every log line should help someone
diagnose a production issue. If it doesn't serve that purpose, it's noise.

## Structured Logging

> **Normative**: Always use key-value pairs. Never interpolate values into the message string.

The message is a **static description** of what happened. Dynamic data goes in
key-value attributes:

```go
// Good: static message, structured fields
slog.Info("order placed", "order_id", orderID, "total", total)

// Bad: dynamic data baked into the message string
slog.Info(fmt.Sprintf("order %d placed for $%.2f", orderID, total))
```

### Key Naming

> **Advisory**: Use `snake_case` for log attribute keys.

Keys should be lowercase, underscore-separated, and consistent across the
codebase: `user_id`, `request_id`, `elapsed_ms`.

### Typed Attributes

For performance-critical paths, use typed constructors to avoid allocations:

```go
slog.LogAttrs(ctx, slog.LevelInfo, "request handled",
    slog.String("method", r.Method),
    slog.Int("status", code),
    slog.Duration("elapsed", elapsed),
)
```

> *Consulte LEVELS-AND-CONTEXT para detalhes.*

## Request-Scoped Logging

> **Advisory**: Derive loggers from context to carry request-scoped fields.

Use middleware to enrich a logger with request ID, user ID, or trace ID, then
pass the enriched logger downstream via context or as an explicit parameter:

```go
func middleware(next http.Handler) http.Handler {
    return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
        logger := slog.With("request_id", requestID(r))
        ctx := context.WithValue(r.Context(), loggerKey, logger)
        next.ServeHTTP(w, r.WithContext(ctx))
    })
}
```

All subsequent log calls in that request carry `request_id` automatically.

> *Consulte LOGGING-PATTERNS para detalhes.*

## What NOT to Log

> **Normative**: Never log secrets, credentials, PII, or high-cardinality unbounded data.

- Passwords, API keys, tokens, session IDs
- Full credit card numbers, SSNs
- Request/response bodies that may contain user data
- Entire slices or maps of unbounded size

> *Consulte LEVELS-AND-CONTEXT para detalhes.*

## Related Skills

- **Error handling**: See [[go-error-handling]] when deciding whether to log or return an error, or for the handle-once pattern
- **Context propagation**: See [[go-context]] when passing request-scoped values (including loggers) through context
- **Performance**: See [[go-performance]] when optimizing hot-path logging or reducing allocations in log calls
- **Code review**: See [[go-code-review]] when reviewing logging practices in Go PRs

## Ver Também

- [[go-style-guide|Go Style Guide]] — Catálogo completo de tópicos Go
- [[go-code-review|Code Review]]
- [[go-context|Context]]
- [[go-error-handling|Error Handling]]
- [[go-performance|Performance]]