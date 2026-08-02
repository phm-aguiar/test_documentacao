---
resumo: "Go Linting é uma abordagem para garantir a consistência e qualidade do código em projetos Go, utilizando um conjunto de linters recomendados que abrangem erros, formatação, estilos e análises estáticas."
---

# Go Linting

## Core Principle

More important than any "blessed" set of linters: **lint consistently across a codebase**.

Consistent linting helps catch common issues and establishes a high bar for code quality without being unnecessarily prescriptive.

## Minimum Recommended Linters

These linters catch the most common issues while maintaining a high quality bar:

| Linter | Purpose |
|--------|---------|
| [errcheck](https://github.com/kisielk/errcheck) | Ensure errors are handled |
| [goimports](https://pkg.go.dev/golang.org/x/tools/cmd/goimports) | Format code and manage imports |
| [revive](https://github.com/mgechev/revive) | Common style mistakes (modern replacement for golint) |
| [govet](https://pkg.go.dev/cmd/vet) | Analyze code for common mistakes |
| [staticcheck](https://staticcheck.dev) | Various static analysis checks |

> **Note**: `revive` is the modern, faster successor to the now-deprecated `golint`.

## Example Configuration

> See `assets/golangci.yml` when creating a new `.golangci.yml` or comparing your existing config against a recommended baseline.

Create `.golangci.yml` in your project root:

```yaml
linters:
  enable:
    - errcheck
    - goimports
    - revive
    - govet
    - staticcheck

linters-settings:
  goimports:
    local-prefixes: github.com/your-org/your-repo
  revive:
    rules:
      - name: blank-imports
      - name: context-as-argument
      - name: error-return
      - name: error-strings
      - name: exported

run:
  timeout: 5m
```

### Running

```bash
# Install
go install github.com/golangci/golangci-lint/cmd/golangci-lint@latest

# Run all linters
golangci-lint run

# Run on specific paths
golangci-lint run ./pkg/...
```

## Nolint Directives

When suppressing a lint finding, always explain why:

```go
//nolint:errcheck // fire-and-forget logging; error is not actionable
_ = logger.Sync()
```

Rules:
- Use `//nolint:lintername` — never bare `//nolint`
- Place the comment on the same line as the finding
- Include a justification after `//`

## Related Skills

- **Style foundations**: See [[go-style-core]] when resolving style questions that linters enforce (formatting, nesting, naming)
- **Code review**: See [[go-code-review]] when combining linter output with a manual review checklist
- **Error handling**: See [[go-error-handling]] when errcheck flags unhandled errors and you need to decide how to handle them
- **Testing**: See [[go-testing]] when running linters alongside tests in CI pipelines

## Ver Também

- [[go-style-guide|Go Style Guide]] — Catálogo completo de tópicos Go
- [[go-code-review|Code Review]]
- [[go-error-handling|Error Handling]]
- [[go-style-core|Style Core]]
- [[go-testing|Testing]]