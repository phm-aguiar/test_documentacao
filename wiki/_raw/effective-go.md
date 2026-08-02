---
resumo: "O documento 'Effective Go' é uma guia oficial sobre como escrever código em Go de forma eficaz, usando formatação automática e regras claras para nomes de pacotes e funções. O foco está em praticidades que facilitam a leitura e manutenção do código."
---

# Effective Go

> [!tldr] Documento canônico da linguagem Go. Escrito originalmente para Go 1.0 (2009), não cobre generics, módulos ou bibliotecas recentes. Para mudanças, veja [release notes](https://go.dev/doc/devel/release).

**Fonte**: [go.dev/doc/effective_go](https://go.dev/doc/effective_go)

> **Nota**: Este documento foi escrito para Go's release em 2009 e não é ativamente atualizado. Embora continue sendo um bom guia para usar a linguagem core, ele não cobre mudanças significativas (generics), ecossistema (modules), ou bibliotecas adicionadas desde então. Veja [issue 28782](https://go.dev/issue/28782).

## Formatting

With Go we take an unusual approach and let the machine take care of most formatting issues. The `gofmt` program reads a Go program and emits the source in a standard style of indentation and vertical alignment, retaining and if necessary reformatting comments. If you want to know how to handle some new layout situation, run `gofmt`; if the answer doesn't seem right, rearrange your program, don't work around it.

Key formatting points:
- Use tabs for indentation; `gofmt` emits them by default
- No line length limit — wrap when it feels right
- Go has no semicolons; the lexer inserts them automatically

## Names

### Package Names
- Lowercase, single-word names; no underscores or mixedCaps
- Keep names short and concise
- Avoid `util`, `common`, `misc` — these are meaningless

### Getters
- Don't use `Get` prefix: use `Owner()` not `GetOwner()`
- Setter with `SetOwner()` is fine

### Interface Names
- One-method interfaces: method name + `er` suffix (`Reader`, `Writer`, `Formatter`)

### MixedCaps
- Use `MixedCaps` or `mixedCaps`, not underscores
- Unexported: `maxLength` not `MAX_LENGTH` or `max_length`

## Control Structures

### If
Accepts an optional initialization statement:
```go
if err := file.Chmod(0664); err != nil {
    log.Print(err)
    return err
}
```

### For
Go's only looping construct:
```go
// Like C for
for init; condition; post { }

// Like C while
for condition { }

// Like C for(;;)
for { }

// Range
for key, value := range m { }
```

### Switch
Go's switch is more general: expressions need not be constants, cases evaluate top-to-bottom, and there's no automatic fallthrough.

### Type Switch
A switch that discovers the dynamic type of an interface variable:
```go
switch v := i.(type) {
case int:
    fmt.Printf("twice %v is %v\n", v, v*2)
case string:
    fmt.Printf("%q is %v bytes long\n", v, len(v))
default:
    fmt.Printf("I don't know about type %T!\n", v)
}
```

## Data

### Allocation with `new`
`new(T)` allocates zeroed storage for a new item of type T and returns `*T`.

### Constructors and Composite Literals
Use composite literals to create new instances:
```go
a := [...]string{Enone: "no error", Eio: "Eio", Einval: "invalid argument"}
```

### Allocation with `make`
`make(T, args)` creates slices, maps, and channels only. It returns an initialized (not zeroed) value of type T, not `*T`.

### Arrays
Arrays are values. Assigning one array to another copies all elements. In Go, arrays are rarely used directly; use slices instead.

### Slices
Slices wrap arrays to give a more general, powerful, and convenient interface to sequences of data:
```go
var buf []byte
buf = append(buf, 'a', 'b', 'c')
```

### Maps
A convenient and powerful built-in data structure that associates values of one type (the key) with values of another type:
```go
timeZone := map[string]int{
    "UTC":  0*60*60,
    "EST": -5*60*60,
}
```

### Printing
Formatted printing in Go uses a style similar to C's `printf` family:
```go
fmt.Printf("Hello %d\n", 23)
fmt.Fprint(os.Stdout, "Hello ", 23, "\n")
```

### Append
`append` appends items to slices, growing the underlying array as needed:
```go
x := []int{1,2,3}
x = append(x, 4, 5, 6)
```

## Methods

### Pointers vs. Values
The rule about pointers vs. values for receivers is: value methods can be invoked on pointers and values, but pointer methods can only be invoked on pointers.

## Embedding

Go does not provide the typical type-driven notion of subclassing, but it does have the ability to "borrow" pieces of an implementation by embedding types within a struct or interface:
```go
type ReadWriter struct {
    *Reader  // *bufio.Reader
    *Writer  // *bufio.Writer
}
```

## Errors

Library routines often return some sort of error indication. Go's multivalue return makes it easy to report an error without overloading the return value.

```go
f, err := os.Open("filename.ext")
if err != nil {
    log.Fatal(err)
}
```

The `error` type is a built-in interface:
```go
type error interface {
    Error() string
}
```

---

## Ver Também

- [[go-style-guide|Go Style Guide]] — Catálogo completo de tópicos Go
- [[go-code-review|Go Code Review Checklist]] — Checklist sistemática
- [[go-naming|Go Naming]] — Convenções de nomes
- [[go-interfaces|Go Interfaces]] — Interfaces e composição
- [[go-error-handling|Go Error Handling]] — Tratamento de erros
- [[go-concurrency|Go Concurrency]] — Concorrência e goroutines
- [[go-testing|Go Testing]] — Padrões de teste
- [[references/go/go-code-review-rules|Code Review Rules]] — 59 regras do Uber Go Style Guide