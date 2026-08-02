---
resumo: "O Go Wiki: Code Review Comments é uma guia oficial com checklist de comentários úteis para revisões de código em Go. Os principais pontos incluem usar frases completas em comentários, cuidado ao copiar structs com campos ponteiros/slices, preferir declarações de slices nulos, evitar o uso excessivo do panic e incluir exemplos em novos pacotes."
---

# Go Wiki: Code Review Comments

> [!tldr] Checklist oficial da comunidade Go com comentários comuns feitos durante revisões de código. Suplemento ao [Effective Go](https://go.dev/doc/effective_go).

**Fonte**: [go.dev/wiki/CodeReviewComments](https://go.dev/wiki/CodeReviewComments)

> **Nota**: Por favor [discuta mudanças](https://go.dev/issue/new?title=wiki%3A+CodeReviewComments+change&body=&labels=Documentation) antes de editar esta página, mesmo mudanças *menores*.

## Comment Sentences

Comments documenting declarations should be full sentences, even if that seems a little redundant. Comments should begin with the name of the thing being described and end in a period:

```go
// Request represents a request to run a command.
type Request struct { ... }

// Encode writes the JSON encoding of req to w.
func Encode(w io.Writer, req *Request) { ... }
```

## Copying

Be careful about copying structs that contain pointer/slice fields, or have methods with pointer receivers. Use `go vet` to detect inadvertent copies.

## Declaring Empty Slices

Prefer `var t []string` over `t := []string{}`. The former declares a nil slice, while the latter is non-nil but zero-length. They are functionally equivalent — `len` and `cap` are both zero — but the nil slice is the preferred style.

## Don't Panic

Use error returns for normal error handling. Only panic for truly exceptional cases, like programmer error or unrecoverable state.

## Examples

When adding a new package, include examples of intended usage: a runnable `Example` function or tests demonstrating a complete call sequence.

## Handle Errors

Do not discard errors with `_`. Handle them, return them, or (in truly exceptional situations) panic. The `errcheck` tool can help find discarded errors.

## Import Blank

`import _ "pkg"` should only be used in `main` packages or in tests for side effects.

## In-Band Errors

Don't use special values (-1, "", nil) to signal errors. Use multiple return values with an error or a boolean.

## Initialisms

Words in names that are initialisms or acronyms (URL, HTTP, ID) should have consistent case: `ServeHTTP`, `xmlHTTPRequest`, `appID`.

## Line Length

There is no rigid line length limit, but avoid uncomfortably long lines. Break lines naturally.

## Named Result Parameters

Use named result parameters when they clarify meaning. Don't use them just to enable naked returns in long functions.

## Package Comments

Package comments appear before the package clause. For `package main`, the comment can appear after the package line.

## Pass Values

Don't pass pointers as function arguments just to save a few bytes. If a function only reads its argument, pass by value.

## Receiver Type

Use pointer receivers if the method needs to mutate the receiver, or if the receiver is large. Use value receivers for small, immutable structs.

## Useful Test Failures

Test failure messages should include what was wrong, the inputs, what was actually got, and what was wanted:

```go
if got != tt.want {
    t.Errorf("Foo(%q) = %d; want %d", tt.in, got, tt.want)
}
```

## Ver Também

- [[go-style-guide|Go Style Guide]] — Catálogo completo de tópicos Go
- [[go-code-review|Go Code Review Checklist]] — Checklist sistemática
- [[go-documentation|Go Documentation]] — Doc comments e exemplos
- [[go-naming|Go Naming]] — Convenções de nomes
- [[go-error-handling|Go Error Handling]] — Tratamento de erros
- [[go-concurrency|Go Concurrency]] — Concorrência e goroutines
- [[go-interfaces|Go Interfaces]] — Interfaces e composição
- [[go-context|Go Context]] — Contextos e cancelamento
- [[references/go/effective-go|Effective Go]] — Guia canônico
- [[references/go/go-code-review-rules|Code Review Rules]] — 59 regras do Uber Go Style Guide