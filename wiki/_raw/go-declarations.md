---
resumo: "Este texto aborda práticas de declaração e inicialização em Go, incluindo agrupamento de declarações relacionadas, limitação do escopo das variáveis, formatação de literais compostos, uso de literais de string bruta e evitar sombreamento de nomes de identificadores internos."
---

# Go Declarations and Initialization

## Group Similar Declarations

Group related `var`, `const`, `type` in parenthesized blocks. Separate
**unrelated** declarations into distinct blocks.

```go
// Bad
const a = 1
const b = 2

// Good
const (
    a = 1
    b = 2
)
```

Inside functions, group adjacent vars even if unrelated:

```go
var (
    caller  = c.name
    format  = "json"
    timeout = 5 * time.Second
)
```

## Variable Scope

Use if-init to limit scope when the result is only needed for the error check:

```go
if err := os.WriteFile(name, data, 0644); err != nil {
    return err
}
```

Don't reduce scope if it forces deeper nesting or you need the result outside
the `if`. Move constants into functions when only used there.

> *Consulte SCOPE para detalhes.*

## Composite Literal Formatting

Use field names for external package types. Match closing brace indentation
with the opening line. Omit repeated type names in slice/map literals
(`gofmt -s`).

> *Consulte INITIALIZATION para detalhes.*

> *Consulte LITERALS para detalhes.*

## Raw String Literals

Use backtick strings to avoid hand-escaped characters:

```go
// Bad
wantError := "unknown name:\"test\""

// Good
wantError := `unknown name:"test"`
```

Ideal for regex, SQL, JSON, and multi-line text.

## Avoid Shadowing Built-In Names

Never use predeclared identifiers (`error`, `string`, `len`, `cap`, `append`,
`copy`, `new`, `make`, `close`, `delete`, `panic`, `recover`, `any`, `true`,
`false`, `nil`, `iota`) as names. Use `go vet` to detect.

```go
// Bad — shadows the builtin
var error string

// Good
var errorMessage string
```

> *Consulte SHADOWING para detalhes.*

---

## Related Skills

- **Naming conventions**: See [[go-naming]] when choosing variable names, constant names, or deciding name length by scope
- **Data structures**: See [[go-data-structures]] when choosing between `new` and `make`, or initializing slices and maps
- **Control flow scoping**: See [[go-control-flow]] when using if-init, `:=` redeclaration, or avoiding variable shadowing
- **Capacity hints**: See [[go-performance]] when pre-allocating maps or slices with known sizes

## Ver Também

- [[go-style-guide|Go Style Guide]] — Catálogo completo de tópicos Go
- [[go-control-flow|Control Flow]]
- [[go-data-structures|Data Structures]]
- [[go-naming|Naming]]
- [[go-performance|Performance]]