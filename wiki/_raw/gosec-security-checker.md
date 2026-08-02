---
resumo: "O gosec é um ferramenta de análise de código-fonte para identificar problemas de segurança em projetos Go, examinando a representação AST e SSA do código. É essencial para serviços que lidam com entrada do usuário."
---

# gosec — Go Security Checker

> [!tldr] Inspects source code for security problems by scanning the Go AST and SSA code representation. Essential for services handling user input.

**Repo**: [github.com/securego/gosec](https://github.com/securego/gosec)

## Install

```bash
go install github.com/securego/gosec/v2/cmd/gosec@latest
```

## Available Rules

| Category | Range | Focus |
|----------|-------|-------|
| General | G1xx | Hardcoded credentials, unsafe usage, HTTP hardening, cookie security |
| Injection | G2xx | Query/template/command construction risks |
| File/Path | G3xx | Permissions, traversal, temp files, archive extraction |
| Crypto/TLS | G4xx | Crypto and TLS weaknesses |
| Blocklisted | G5xx | Blocklisted imports |
| Go-specific | G6xx | Range aliasing, slice bounds |
| Taint | G7xx | SQL injection, command injection, path traversal, SSRF, XSS |

## Annotating Code

Suppress false positives with `#nosec`:

```go
tr := &http.Transport{
    TLSClientConfig: &tls.Config{
        InsecureSkipVerify: true, // #nosec G402 -- Verified safe in dev environment
    },
}
```

## golangci-lint Integration

Enable via `.golangci.yml`:
```yaml
linters:
  enable:
    - gosec
```

---

## Ver Também
- [[go-linting|Go Linting]] — Configuração de golangci-lint
- [[go-defensive|Go Defensive]] — Programação defensiva em Go
- references/go/[[go-code-review-rules|Code Review Rules]] — 59 regras do Uber Go Style Guide