---
resumo: "Este texto aborda padrões de desempenho em Go, incluindo a evitação de conversões repetidas de string para byte, passagem de valores em vez de ponteiros em funções, e benchmarking e profiling. É recomendado medir antes e depois de otimizações usando o framework de benchmark e ferramentas de perfilamento do Go."
---

# Go Performance Patterns


## Avoid Repeated String-to-Byte Conversions

Convert a fixed string to `[]byte` once outside the loop:

```go
data := []byte("Hello world")
for i := 0; i < b.N; i++ {
    w.Write(data) // ~7x faster than []byte("...") each iteration
}
```

> *Consulte STRING-OPTIMIZATION para detalhes.*

## Pass Values

Don't pass pointers as function arguments just to save a few bytes. If a function refers to its argument `x` only as `*x` throughout, then the argument shouldn't be a pointer.

```go
func process(s string) { // not *string — strings are small fixed-size headers
    fmt.Println(s)
}
```

**Common pass-by-value types**: `string`, `io.Reader`, small structs.

**Exceptions**:
- Large structs where copying is expensive
- Small structs that might grow in the future

## Benchmarking and Profiling

Always measure before and after optimizing. Use Go's built-in benchmark framework and profiling tools.

```bash
go test -bench=. -benchmem -count=10 ./...
```

> *Consulte BENCHMARKS para detalhes.*

> **Validation**: After applying optimizations, run `bash scripts/bench-compare.sh` to measure the actual impact. Only keep optimizations with measurable improvement.

## Related Skills

- **Data structures**: See [[go-data-structures]] when choosing between slices, maps, and arrays, or understanding allocation semantics
- **Declaration patterns**: See [[go-declarations]] when using `make` with capacity hints or initializing maps and slices
- **Concurrency**: See [[go-concurrency]] when parallelizing work across goroutines or using sync.Pool for buffer reuse
- **Style principles**: See [[go-style-core]] when deciding whether an optimization is worth the readability cost

## Ver Também

- [[go-style-guide|Go Style Guide]] — Catálogo completo de tópicos Go
- [[go-concurrency|Concurrency]]
- [[go-data-structures|Data Structures]]
- [[go-declarations|Declarations]]
- [[go-style-core|Style Core]]