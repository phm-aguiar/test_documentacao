---
resumo: "O 'bodyclose' é uma ferramenta de análise estática que verifica se o 'res.Body' em código HTTP cliente é corretamente fechado, evitando vazamentos de conexão TCP."
---

# bodyclose

> [!tldr] Static analysis tool which checks whether `res.Body` is correctly closed. Essential for HTTP client code to prevent TCP connection leaks.

**Repo**: [github.com/timakin/bodyclose](https://github.com/timakin/bodyclose)

## How to Use

Run with `go vet` (Go ≥ 1.12):

```bash
go vet -vettool=$(which bodyclose) ./...
```

### Options

Enable additional checks with `-check-consumption` to verify response bodies are consumed:

```bash
go vet -vettool=$(which bodyclose) -check-consumption ./...
```

## Supported Consumption Patterns

When `-check-consumption` is enabled:
- `io.Copy(io.Discard, resp.Body)`
- `io.ReadAll(resp.Body)`
- `json.NewDecoder(resp.Body)`
- `bufio.NewScanner(resp.Body)`
- `bufio.NewReader(resp.Body)`

Custom consumption patterns may trigger false positives. Use `//nolint:bodyclose` to suppress.

---

## Ver Também
- [[go-linting|Go Linting]] — Configuração de golangci-lint
- [[references/go/go-code-review-rules|Code Review Rules]] — 59 regras do Uber Go Style Guide