---
resumo: "Este texto aborda boas práticas para o design de funções em Go, incluindo regras para assinaturas de função, uso adequado de parâmetros e formatação de strings. Sugere seguir uma linha única para as assinaturas das funções, quando possível, e usar nomes específicos para argumentos booleanos. Também destaca a importância de utilizar formatadores específicos como `printf` e evitar o uso direto de booleanos desnecessários."
---

# Go Function Design

> **When this skill does NOT apply**: For functional options constructors (`WithTimeout`, `WithLogger`), see [[go-functional-options]]. For error return conventions, see [[go-error-handling]]. For naming functions and methods, see [[go-naming]].

## Function Signatures

> *Consulte SIGNATURES para detalhes.*

Keep the signature on a single line when possible. When it must wrap, put **all
arguments on their own lines** with a trailing comma:

```go
func (r *SomeType) SomeLongFunctionName(
    foo1, foo2, foo3 string,
    foo4, foo5, foo6 int,
) {
    foo7 := bar(foo1)
}
```

Add `/* name */` comments for ambiguous arguments, or better yet, replace naked
`bool` parameters with custom types.

## Printf and Stringer

> *Consulte PRINTF-STRINGER para detalhes.*

### Printf-style Function Names

Functions that accept a format string should end in `f` for `go vet` support.
Declare format strings as `const` when used outside `Printf` calls.

Prefer `%q` over `%s` with manual quoting when formatting strings for logging
or error messages — it safely escapes special characters and wraps in quotes:

```go
return fmt.Errorf("unknown key %q", key) // produces: unknown key "foo\nbar"
```

See **go-functional-options** when designing a constructor with 3+ optional
parameters.

## Related Skills

- **Error returns**: See [[go-error-handling]] when designing error return patterns or wrapping errors in multi-return functions
- **Naming conventions**: See [[go-naming]] when naming functions, methods, or choosing getter/setter patterns
- **Functional options**: See [[go-functional-options]] when designing a constructor with 3+ optional parameters
- **Formatting principles**: See [[go-style-core]] when deciding line length, naked returns, or signature formatting

## Ver Também

- [[go-style-guide|Go Style Guide]] — Catálogo completo de tópicos Go
- [[go-error-handling|Error Handling]]
- [[go-functional-options|Functional Options]]
- [[go-naming|Naming]]
- [[go-style-core|Style Core]]