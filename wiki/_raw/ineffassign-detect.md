---
resumo: "O 'ineffassign' é uma ferramenta em Go que detecta atribuições ineficazes em código, identificando variáveis que são atribuídas mas não usadas posteriormente. Isso ajuda a encontrar código morto e erros lógicos."
---

# ineffassign

> [!tldr] Detect ineffectual assignments in Go code. An assignment is ineffectual if the variable assigned is not thereafter used. Catches dead code and logic errors.

**Repo**: [github.com/gordonklaus/ineffassign](https://github.com/gordonklaus/ineffassign)

## Install

```bash
go install github.com/gordonklaus/ineffassign@latest
```

## Exit Codes

- `1` — Problems found in checked files
- `3` — Invalid arguments

## Ver Também
- [[go-linting|Go Linting]] — Configuração de golangci-lint
- [[go-performance|Go Performance]] — Otimização