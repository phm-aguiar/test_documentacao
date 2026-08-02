---
resumo: "O 'exhaustive' é uma ferramenta que verifica a exhaustividade de declarações switch em código Go, garantindo que todos os valores iota sejam cobertos. Também pode ser usado para verificar chaves em literais de mapa."
---

# exhaustive

> [!tldr] Checks exhaustiveness of enum switch statements in Go source code. Ensures all `iota` constants are covered in switch cases.

**Repo**: [github.com/nishanths/exhaustive](https://github.com/nishanths/exhaustive)

## Usage

```bash
exhaustive [flags] [packages]
```

Package integration:
```go
import "github.com/nishanths/exhaustive"
```

The `exhaustive.Analyzer` variable follows the [`golang.org/x/tools/go/analysis`](https://pkg.go.dev/golang.org/x/tools/go/analysis) interface.

## Map Key Checking

Specify `-check=switch,map` to also check exhaustiveness of keys in map literals:

```go
var m = map[token.Token]rune{
    token.Add:      '+',
    token.Subtract: '-',
    token.Multiply: '*',
    token.Quotient: '/',
}
```

```
calc.go:14:9: missing keys in map of key type token.Token: token.Remainder
```

---

## Ver Também
- [[go-linting|Go Linting]] — Configuração de golangci-lint
- [[references/go/go-enum|Go Enum]] — Enums type-safe em Go
- [[references/go/go-code-review-rules|Code Review Rules]] — 59 regras do Uber Go Style Guide