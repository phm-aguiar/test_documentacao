---
resumo: "Detecta atribuições ineficazes em código Go, onde a variável atribuída não é utilizada posteriormente."
---

# ineffassign

> [!tldr] Detect ineffectual assignments in Go code. An assignment is ineffectual if the variable assigned is not thereafter used. Catches dead code and logic errors.

**Repo**: [github.com/gordonklaus/ineffassign](https://github.com/gordonklaus/ineffassign)

---

## Limitations

This tool misses some cases because it does not consider any type information in its analysis. For example, assignments to struct fields are never marked as ineffectual. It should, however, never give any false positives.

---

## Install

```bash
go install github.com/gordonklaus/ineffassign@latest
```

---

## Usage

```bash
ineffassign ./...
```

Analyzes all packages beneath the current directory.

---

## Exit Codes

- `1` — Problems found in checked files
- `3` — Invalid arguments

---

## golangci-lint Integration

Enable via `.golangci.yml`:
```yaml
linters:
  enable:
    - ineffassign
```

---

## Ver Também
- [[go-linting|Go Linting]] — Configuração de golangci-lint
- [[go-performance|Go Performance]] — Otimização
