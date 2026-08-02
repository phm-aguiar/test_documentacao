---
resumo: "O goimports é um comando que atualiza as linhas de importação em arquivos Go, adicionando as necessárias e removendo as não utilizadas. É uma extensão do `gofmt`, formatando o código da mesma forma."
---

# goimports

> [!tldr] Command goimports updates your Go import lines, adding missing ones and removing unreferenced ones. Superset of `gofmt`.

**Fonte**: [pkg.go.dev/golang.org/x/tools/cmd/goimports](https://pkg.go.dev/golang.org/x/tools/cmd/goimports)

## Overview

In addition to fixing imports, goimports also formats your code in the same style as `gofmt` so it can be used as a replacement for your editor's gofmt-on-save hook.

## Usage with golangci-lint

`goimports` is one of the recommended linters in the minimum set:

```yaml
# .golangci.yml
linters:
  enable:
    - goimports

linters-settings:
  goimports:
    local-prefixes: github.com/your-org/your-repo
```

---

## Ver Também

- [[go-linting|Go Linting]] — Configuração de golangci-lint
- [[go-style-guide|Go Style Guide]] — Catálogo completo de tópicos Go
- [[references/go/go-code-review-rules|Code Review Rules]] — 59 regras do Uber Go Style Guide