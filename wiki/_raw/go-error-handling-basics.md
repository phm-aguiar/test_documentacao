---
resumo: "Este texto discute estratégias de tratamento de erros em Go, incluindo como escolher o método de envolvimento de erro com base na localização do código e no contexto necessário para o chamador. Também aborda como lidar com erros, decidir entre ignorá-los, retorná-los ou registrar fatalmente/paniciar."
---

# Go Error Handling


## Choosing an Error Strategy

1. System boundary (RPC, IPC, storage)? → Wrap with `%v` to avoid leaking internals
2. Caller needs to match specific conditions? → Sentinel or typed error, wrap with `%w`
3. Caller just needs debugging context? → `fmt.Errorf("...: %w", err)`
4. Leaf function, no wrapping needed? → Return the error directly

**Default**: wrap with `%w` and place it at the end of the format string.

## Handling Errors

When encountering an error, make a **deliberate choice** — do not discard
with `_`:

1. **Handle immediately** — address the error and continue
2. **Return to caller** — optionally wrapped with context
3. **In exceptional cases** — `log.Fatal` or `panic`

To intentionally ignore: add a comment explaining why.

```go
n, _ := b.Write(p) // never returns a non-nil error
```

For related concurrent operations, use
[`errgroup`](https://pkg.go.dev/golang.org/x/sync/errgroup):

```go
g, ctx := errgroup.WithContext(ctx)
g.Go(func() error { return task1(ctx) })
g.Go(func() error { return task2(ctx) })
if err := g.Wait(); err != nil { return err }
```

### Avoid In-Band Errors

Don't return `-1`, `nil`, or empty string to signal errors. Use multiple
returns:

```go
// Bad: In-band error value
func Lookup(key string) int  // returns -1 for missing

// Good: Explicit error or ok value
func Lookup(key string) (string, bool)
```

This prevents callers from writing `Parse(Lookup(key))` — it causes a
compile-time error since `Lookup(key)` has 2 outputs.

## Error Types

> **Advisory**: Recommended best practice.

| Caller needs to match? | Message type | Use |
|------------------------|--------------|-----|
| No | static | `errors.New("message")` |
| No | dynamic | `fmt.Errorf("msg: %v", val)` |
| Yes | static | `var ErrFoo = errors.New("...")` |
| Yes | dynamic | custom `error` type |

**Default**: Wrap with `fmt.Errorf("...: %w", err)`. Escalate to sentinels for
`errors.Is()`, to custom types for `errors.As()`.

> *Consulte ERROR-TYPES para detalhes.*

## Related Skills

- **Error naming**: See [[go-naming]] when naming sentinel errors (`ErrFoo`) or custom error types
- **Testing errors**: See [[go-testing]] when testing error semantics with `errors.Is`/`errors.As` or writing error-checking helpers
- **Panic handling**: See [[go-defensive]] when deciding between panic and error returns, or writing recover guards
- **Guard clauses**: See [[go-control-flow]] when structuring early-return error flow or reducing nesting
- **Logging decisions**: See [[go-logging]] when choosing log levels, configuring structured logging, or deciding what context to include in log messages

## Ver Também

- [[go-style-guide|Go Style Guide]] — Catálogo completo de tópicos Go
- [[go-control-flow|Control Flow]]
- [[go-defensive|Defensive]]
- [[go-logging|Logging]]
- [[go-naming|Naming]]
- [[go-testing|Testing]]