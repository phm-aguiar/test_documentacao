---
resumo: "gocyclo é uma ferramenta em Go que calcula a complexidade ciclomática de funções em código-fonte Go. A complexidade ciclomática indica o número de caminhos possíveis através do código, e uma alta complexidade sugere a necessidade de mais casos de teste e potencialmente dificuldade na compreensão."
---

# gocyclo

> [!tldr] Calculates [cyclomatic complexities](https://en.wikipedia.org/wiki/Cyclomatic_complexity) of functions in Go source code. Higher complexity = more test cases needed, potentially harder to understand.

**Repo**: [github.com/fzipp/gocyclo](https://github.com/fzipp/gocyclo)

## Install

```bash
go install github.com/fzipp/gocyclo/cmd/gocyclo@latest
```

## Examples

```bash
gocyclo .
gocyclo -top 10 src/
gocyclo -over 25 docker
gocyclo -avg .
gocyclo -over 3 -avg gocyclo/
```

Example output:
```
9 gocyclo (*complexityVisitor).Visit complexity.go:30:1
8 main main cmd/gocyclo/main.go:53:1
7 gocyclo (*fileAnalyzer).analyzeDecl analyze.go:96:1
4 gocyclo Analyze analyze.go:24:1
Average: 2.72
```

## Recommended Threshold

Functions exceeding ~15 cyclomatic complexity should be considered for refactoring. The `-over` flag helps identify these.

---

## Ver Também
- [[go-linting|Go Linting]] — Configuração de golangci-lint
- [[go-functions|Go Functions]] — Organização e boas práticas de funções