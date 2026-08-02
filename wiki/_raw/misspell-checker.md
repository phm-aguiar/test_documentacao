---
resumo: "O misspell é uma ferramenta de correção ortográfica rápida para arquivos em inglês, especialmente projetos Go. Permite verificar e corrigir erros gramaticais comuns em textos, comentários e outros tipos de fontes."
---

# misspell

> [!tldr] Correct commonly misspelled English words in source files. 100-1000x faster than other spelling correctors. For `.go` files, only checks spelling in comments.

**Repo**: [github.com/client9/misspell](https://github.com/client9/misspell)

## Usage

```bash
$ misspell all.html your.txt important.md files.go
your.txt:42:10 found "langauge" a misspelling of "language"
```

### Key Flags

| Flag | Description |
|------|-------------|
| `-w` | Overwrite file with corrections |
| `-error` | Exit with 2 if misspelling found |
| `-locale US\|UK` | Correct for American or British English |
| `-source go\|text\|auto` | Source mode (go = only check comments) |
| `-i "list"` | Ignore specific corrections (comma-separated) |
| `-f template` | Custom output format (CSV, SQLite, Go template) |

## British vs American English

```bash
# Convert to American spelling
misspell -locale US important.txt

# Convert to British spelling
echo "My favorite color is blue" | misspell -locale UK
```

## golangci-lint Integration

Enable via `.golangci.yml`:
```yaml
linters:
  enable:
    - misspell
```

---

## Ver Também
- [[go-linting|Go Linting]] — Configuração de golangci-lint
- [[go-documentation|Go Documentation]] — Doc comments