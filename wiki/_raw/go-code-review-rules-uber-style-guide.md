---
resumo: "O texto descreve as regras do estilo do Uber Go Code Guide, incluindo pontos sobre ponteiros para interfaces e receptores de métodos em Go. As regras promovem a eficiência e consistência no código Go, sugerindo práticas recomendadas que contribuem para um código limpo e manter."
---

# Go Code Review Rules — 59 Regras do Uber Go Style Guide

> [!tldr] Consolidação completa das 59 regras do [Uber Go Style Guide](https://github.com/uber-go/guide) (tradução PT-BR), com exemplos de código Ruim vs Bom. Originalmente criado por [Prashant Varanasi](https://github.com/prashantv) e [Simon Newton](https://github.com/nomis52).

**Fontes canônicas**: [Effective Go](https://golang.org/doc/effective_go.html) · [Go Wiki CommonMistakes](https://go.dev/wiki/CommonMistakes) · [Go Wiki CodeReviewComments](https://github.com/golang/go/wiki/CodeReviewComments)

**Ferramentas**: `gofmt` · `goimports` · `golint` · `go vet` · `golangci-lint`

## Regras

### 01 — Ponteiros para Interfaces

Você quase nunca precisa de um ponteiro para uma interface. Você deve estar passando interfaces como valores — os dados subjacentes ainda podem ser um ponteiro.

Uma interface possui dois campos:
1. Um ponteiro para alguma informação específica do tipo ("tipo").
2. Ponteiro de dados. Se os dados armazenados são um ponteiro, eles são armazenados diretamente. Se os dados armazenados são um valor, então um ponteiro para o valor é armazenado.

Se você deseja que os métodos da interface modifiquem os dados subjacentes, você deve usar um ponteiro.

### 03 — Receptores e Interfaces

Métodos com receptores de valor podem ser chamados em ponteiros, assim como em valores. Métodos com receptores de ponteiro só podem ser chamados em ponteiros ou [valores endereçáveis](https://golang.org/ref/spec#Method_values).

```go
type S struct {
  data string
}

func (s S) Read() string {
  return s.data
}

func (s *S) Write(str string) {
  s.data = str
}

// Não podemos obter ponteiros para valores armazenados em mapas, porque eles não são
// valores endereçáveis.
sVals := map[int]S{1: {"A"}}

// Podemos chamar o método Read em valores armazenados no mapa porque o método Read
// tem um receptor de valor, que não requer que o valor seja endereçável.
sVals[1].Read()

// Não podemos chamar o método Write em valores armazenados no mapa porque o método Write
// tem um receptor de ponteiro, e não é possível obter um ponteiro
// para um valor armazenado em um mapa.

sPtrs := map[int]*S{1: {"A"}}

// Podemos chamar tanto Read quanto Write se o mapa armazenar ponteiros,
// porque os ponteiros são intrinsecamente endereçáveis.
sPtrs[1].Read()
sPtrs[1].Write("test")
```

De forma semelhante, uma interface pode ser satisfeita por um ponteiro, mesmo que o método tenha um receptor de valor.

```go
type F interface {
  f()
}

type S1 struct{}
func (s S1) f() {}

type S2 struct{}
func (s *S2) f() {}

s1Val := S1{}
s1Ptr := &S1{}
s2Val := S2{}
s2Ptr := &S2{}

var i F
i = s1Val
i = s1Ptr
i = s2Ptr

// O seguinte não compila, já que s2Val é um valor, e não há um receptor de valor para f.
//   i = s2Val
```

O Effective Go tem uma boa explicação sobre [Ponteiros vs. Valores](https://golang.org/doc/effective_go.html#pointers_vs_values).

### 05 — Copie Slices e Maps nos Limites

Slices e maps contêm ponteiros para os dados subjacentes, então tenha cuidado com cenários em que eles precisam ser copiados.

**Recebendo Slices e Maps:**

**Ruim:**
```go
func (d *Driver) SetTrips(trips []Trip) {
  d.trips = trips
}

trips := ...
d1.SetTrips(trips)
// Você quis dizer modificar d1.trips?
trips[0] = ...
```

**Bom:**
```go
func (d *Driver) SetTrips(trips []Trip) {
  d.trips = make([]Trip, len(trips))
  copy(d.trips, trips)
}

trips := ...
d1.SetTrips(trips)
// Agora podemos modificar trips[0] sem afetar d1.trips.
trips[0] = ...
```

**Retornando Slices e Maps:**

**Ruim:**
```go
type Stats struct {
  mu sync.Mutex
  counters map[string]int
}

func (s *Stats) Snapshot() map[string]int {
  s.mu.Lock()
  defer s.mu.Unlock()
  return s.counters
}

// snapshot não está mais protegido pelo mutex, então qualquer
// acesso ao snapshot está sujeito a corridas de dados.
snapshot := stats.Snapshot()
```

**Bom:**
```go
type Stats struct {
  mu sync.Mutex
  counters map[string]int
}

func (s *Stats) Snapshot() map[string]int {
  s.mu.Lock()
  defer s.mu.Unlock()
  result := make(map[string]int, len(s.counters))
  for k, v := range s.counters {
    result[k] = v
  }
  return result
}

// Snapshot agora é uma cópia.
snapshot := stats.Snapshot()
```

### 07 — Tamanho do Canal é Um ou Nenhum

Os canais geralmente devem ter um tamanho de um ou serem não armazenados em buffer. Por padrão, os canais não são armazenados em buffer e têm um tamanho de zero. Qualquer outro tamanho deve ser sujeito a um alto nível de escrutínio.

**Ruim:**
```go
// Deve ser suficiente para qualquer pessoa!
c := make(chan int, 64)
```

**Bom:**
```go
// Tamanho de um
c := make(chan int, 1) // ou
// Canal não armazenado em buffer, tamanho zero
c := make(chan int)
```

### 09 — Use `"time"` para lidar com o tempo

O tempo é complicado. Suposições incorretas frequentemente feitas sobre o tempo incluem:
1. Um dia tem 24 horas.
2. Uma hora tem 60 minutos.
3. Uma semana tem 7 dias.
4. Um ano tem 365 dias.
5. [E muitos outros](https://infiniteundo.com/post/25326999628/falsehoods-programmers-believe-about-time)

Portanto, sempre use o pacote [`"time"`](https://golang.org/pkg/time/) ao lidar com o tempo.

**Use `time.Time` para instantes de tempo:**

**Ruim:**
```go
func isActive(now, start, stop int) bool {
  return start <= now && now < stop
}
```

**Bom:**
```go
func isActive(now, start, stop time.Time) bool {
  return (start.Before(now) || start.Equal(now)) && now.Before(stop)
}
```

**Use `time.Duration` para períodos de tempo:**

**Ruim:**
```go
func poll(delay int) {
  for {
    // ...
    time.Sleep(time.Duration(delay) * time.Millisecond)
  }
}
poll(10) // eram segundos ou milissegundos?
```

**Bom:**
```go
func poll(delay time.Duration) {
  for {
    // ...
    time.Sleep(delay)
  }
}
poll(10*time.Second)
```

**Use `time.Time` e `time.Duration` com sistemas externos:**

Use `time.Duration` e `time.Time` em interações com sistemas externos sempre que possível:
- Flags da linha de comando: [`flag`](https://golang.org/pkg/flag/) suporta `time.Duration`
- JSON: [`encoding/json`](https://golang.org/pkg/encoding/json/) suporta `time.Time` como string [RFC 3339](https://tools.ietf.org/html/rfc3339)
- SQL: [`database/sql`](https://golang.org/pkg/database/sql/) suporta conversão de `DATETIME`/`TIMESTAMP`
- YAML: [`gopkg.in/yaml.v2`](https://godoc.org/gopkg.in/yaml.v2) suporta `time.Time` como RFC 3339

Quando não for possível usar `time.Duration`, use `int` ou `float64` e inclua a unidade no nome do campo:

**Ruim:**
```go
// {"interval": 2}
type Config struct {
  Interval int `json:"interval"`
}
```

**Bom:**
```go
// {"intervalMillis": 2000}
type Config struct {
  IntervalMillis int `json:"intervalMillis"`
}
```

### 11 — Envoltório de Erro

Existem três opções principais para propagar erros se uma chamada falhar:

- Retornar o erro original como está
- Adicionar contexto com `fmt.Errorf` e o verbo `%w`
- Adicionar contexto com `fmt.Errorf` e o verbo `%v`

Use `%w` se o chamador deve ter acesso ao erro subjacente. Use `%v` para obscurecer o erro subjacente.

Ao adicionar contexto a erros retornados, mantenha o contexto sucinto, evitando frases como "falha ao":

**Ruim:**
```go
s, err := store.New()
if err != nil {
    return fmt.Errorf(
        "ao criar novo armazenamento: %w", err)
}
```

**Bom:**
```go
s, err := store.New()
if err != nil {
    return fmt.Errorf(
        "novo armazenamento: %w", err)
}
```

### 13 — Lide com os Erros Apenas uma Vez

Quando um chamador recebe um erro de um chamado, ele pode tratá-lo de várias maneiras diferentes dependendo do que sabe sobre o erro. Independentemente de como o chamador lida com o erro, ele deve geralmente lidar com cada erro apenas uma vez.

**Ruim: Registrar o erro e retorná-lo**
```go
u, err := getUser(id)
if err != nil {
  // Ruim: gera muito ruído nos logs
  log.Printf("Não foi possível obter o usuário %q: %v", id, err)
  return err
}
```

**Bom: Encapsule o erro e o retorne**
```go
u, err := getUser(id)
if err != nil {
  return fmt.Errorf("obter usuário %q: %w", id, err)
}
```

**Bom: Registre o erro e degrade graciosamente**
```go
if err := emitMetrics(); err != nil {
  // Falha ao escrever métricas não deve quebrar a aplicação.
  log.Printf("Não foi possível emitir métricas: %v", err)
}
```

**Bom: Corresponda ao erro e degrade graciosamente**
```go
tz, err := getUserTimeZone(id)
if err != nil {
  if errors.Is(err, ErrUsuarioNaoEncontrado) {
    // Usuário não existe. Use o UTC.
    tz = time.UTC
  } else {
    return fmt.Errorf("obter usuário %q: %w", id, err)
  }
}
```

### 15 — Não entre em Pânico

Código em produção deve evitar panics. Panics são uma fonte principal de [falhas em cascata](https://en.wikipedia.org/wiki/Cascading_failure). Se ocorrer um erro, a função deve retornar um erro e permitir que o chamador decida como lidar com ele.

**Ruim:**
```go
func run(args []string) {
  if len(args) == 0 {
    panic("é necessário um argumento")
  }
  // ...
}

func main() {
  run(os.Args[1:])
}
```

**Bom:**
```go
func run(args []string) error {
  if len(args) == 0 {
    return errors.New("é necessário um argumento")
  }
  // ...
  return nil
}

func main() {
  if err := run(os.Args[1:]); err != nil {
    fmt.Fprintln(os.Stderr, err)
    os.Exit(1)
  }
}
```

Panic/recover não é uma estratégia de tratamento de erros. Mesmo nos testes, prefira `t.Fatal` ou `t.FailNow` em vez de panics.

**Ruim em testes:**
```go
f, err := os.CreateTemp("", "test")
if err != nil {
  panic("falha ao configurar o teste")
}
```

**Bom em testes:**
```go
f, err := os.CreateTemp("", "test")
if err != nil {
  t.Fatal("falha ao configurar o teste")
}
```

### 17 — Evite Variáveis Globais Mutáveis

Evite mutar variáveis globais, optando em vez disso pela injeção de dependência. Isso se aplica a ponteiros de funções, assim como outros tipos de valores.

**Ruim:**
```go
// sign.go
var _timeNow = time.Now

func sign(msg string) string {
  now := _timeNow()
  return signWithTime(msg, now)
}

// sign_test.go
func TestSign(t *testing.T) {
  oldTimeNow := _timeNow
  _timeNow = func() time.Time { return someFixedTime }
  defer func() { _timeNow = oldTimeNow }()
  assert.Equal(t, want, sign(give))
}
```

**Bom:**
```go
// sign.go
type signer struct {
  now func() time.Time
}

func newSigner() *signer {
  return &signer{now: time.Now}
}

func (s *signer) Sign(msg string) string {
  now := s.now()
  return signWithTime(msg, now)
}

// sign_test.go
func TestSigner(t *testing.T) {
  s := newSigner()
  s.now = func() time.Time { return someFixedTime }
  assert.Equal(t, want, s.Sign(give))
}
```

### 19 — Evite Usar Nomes Embutidos

A [especificação da linguagem Go](https://golang.org/ref/spec) delineia vários identificadores embutidos que não devem ser usados como nomes em programas Go. Reutilizar esses identificadores como nomes irá sombrear o original.

**Ruim:**
```go
var erro string
// `erro` sombreia o embutido

func lidarComMensagemDeErro(erro string) {
    // `erro` sombreia o embutido
}
```

**Bom:**
```go
var mensagemDeErro string
// `erro` se refere ao embutido

func lidarComMensagemDeErro(msg string) {
    // `erro` se refere ao embutido
}
```

Observe que o compilador não gerará erros ao usar identificadores predefinidos, mas ferramentas como `go vet` devem apontar corretamente esses casos.

### 21 — Sair no Main

Programas Go utilizam [`os.Exit`](https://golang.org/pkg/os/#Exit) ou [`log.Fatal*`](https://golang.org/pkg/log/#Fatal) para sair imediatamente. Chame um dos `os.Exit` ou `log.Fatal*` **apenas em `main()`**. Todas as outras funções devem retornar erros para sinalizar falha.

**Ruim:**
```go
func main() {
  body := readFile(path)
  fmt.Println(body)
}

func readFile(path string) string {
  f, err := os.Open(path)
  if err != nil { log.Fatal(err) }
  b, err := io.ReadAll(f)
  if err != nil { log.Fatal(err) }
  return string(b)
}
```

**Bom:**
```go
func main() {
  body, err := readFile(path)
  if err != nil { log.Fatal(err) }
  fmt.Println(body)
}

func readFile(path string) (string, error) {
  f, err := os.Open(path)
  if err != nil { return "", err }
  b, err := io.ReadAll(f)
  if err != nil { return "", err }
  return string(b), nil
}
```

**Justificativa**: Programas com várias funções que encerram apresentam problemas:
- Fluxo de controle não óbvio
- Difícil de testar
- Falta de limpeza (defer não é executado)

### 23 — Use tags de campo em structs serializadas

Qualquer campo de estrutura que seja serializado em JSON, YAML, ou outros formatos que suportam a nomenclatura de campo baseada em tags deve ser anotado com a tag relevante.

**Ruim:**
```go
type Stock struct {
  Price int
  Name  string
}

bytes, err := json.Marshal(Stock{Price: 137, Name: "UBER"})
```

**Bom:**
```go
type Stock struct {
  Price int    `json:"price"`
  Name  string `json:"name"`
  // Seguro renomear Name para Symbol.
}

bytes, err := json.Marshal(Stock{Price: 137, Name: "UBER"})
```

**Justificativa**: A forma serializada da estrutura é um contrato entre diferentes sistemas. Alterações na estrutura da forma serializada quebram esse contrato.

### 25 — Aguarde as goroutines terminarem

Dada uma goroutine iniciada pelo sistema, deve haver uma maneira de aguardar a saída da goroutine.

**Use `sync.WaitGroup` para múltiplas goroutines:**
```go
var wg sync.WaitGroup
for i := 0; i < N; i++ {
  wg.Add(1)
  go func() {
    defer wg.Done()
    // ...
  }()
}
wg.Wait()
```

**Use `chan struct{}` para uma única goroutine:**
```go
done := make(chan struct{})
go func() {
  defer close(done)
  // ...
}()

<-done  // Aguarda a goroutine terminar
```

### 27 — Desempenho

As diretrizes específicas de desempenho se aplicam apenas ao caminho crítico.

### 29 — Evite conversões repetidas de string para byte

Não crie slices de bytes a partir de uma string fixa repetidamente. Em vez disso, faça a conversão uma vez e capture o resultado.

**Ruim:**
```go
for i := 0; i < b.N; i++ {
  w.Write([]byte("Hello world"))
}
```

**Bom:**
```go
data := []byte("Hello world")
for i := 0; i < b.N; i++ {
  w.Write(data)
}
```

### 31 — Evite linhas excessivamente longas

Evite linhas de código que exijam que os leitores rolem horizontalmente ou virem muito a cabeça. Recomendamos um limite de comprimento de linha suave de **99 caracteres**. Os autores devem tentar quebrar as linhas antes de atingir esse limite, mas não é um limite rígido.

### 33 — Agrupe Declarações Semelhantes

Go suporta a agrupação de declarações semelhantes.

**Ruim:**
```go
import "a"
import "b"

const a = 1
const b = 2

var a = 1
var b = 2

type Area float64
type Volume float64
```

**Bom:**
```go
import (
  "a"
  "b"
)

const (
  a = 1
  b = 2
)

var (
  a = 1
  b = 2
)

type (
  Area float64
  Volume float64
)
```

Agrupe apenas declarações relacionadas. Não agrupe declarações que não têm relação entre si.

### 35 — Nomes de Pacotes

Ao nomear pacotes, escolha um nome que seja:
- Todo em minúsculas. Sem maiúsculas ou sublinhados.
- Não precisa ser renomeado usando imports nomeados na maioria dos locais de chamada.
- Curto e sucinto.
- Não plural. Por exemplo, `net/url`, não `net/urls`.
- Não "comum" (common), "util", "compartilhado" (shared) ou "lib".

### 37 — Alias de Importação

O alias de importação deve ser usado se o nome do pacote não corresponder ao último elemento do caminho de importação.

```go
import (
  "net/http"

  client "example.com/client-go"
  trace "example.com/trace/v2"
)
```

Em todos os outros cenários, o uso de alias de importação deve ser evitado, a menos que haja um conflito direto entre importações.

**Ruim:**
```go
import (
  "fmt"
  "os"
  runtimetrace "runtime/trace"
  nettrace "golang.net/x/trace"
)
```

**Bom:**
```go
import (
  "fmt"
  "os"
  "runtime/trace"

  nettrace "golang.net/x/trace"
)
```

### 39 — Reduza o Aninhamento

O código deve reduzir o aninhamento sempre que possível, lidando com casos de erro/condições especiais primeiro e retornando cedo ou continuando o loop.

**Ruim:**
```go
for _, v := range data {
  if v.F1 == 1 {
    v = process(v)
    if err := v.Call(); err == nil {
      v.Send()
    } else {
      return err
    }
  } else {
    log.Printf("Inválido v: %v", v)
  }
}
```

**Bom:**
```go
for _, v := range data {
  if v.F1 != 1 {
    log.Printf("Inválido v: %v", v)
    continue
  }

  v = process(v)
  if err := v.Call(); err != nil {
    return err
  }
  v.Send()
}
```

### 41 — Declarações de Variáveis no Nível Superior

No nível superior, use a palavra-chave padrão `var`. Não especifique o tipo, a menos que não seja o mesmo tipo que o da expressão.

**Ruim:**
```go
var _s string = F()

func F() string { return "A" }
```

**Bom:**
```go
var _s = F()
// Já que F já declara que retorna uma string, não precisamos especificar
// o tipo novamente.

func F() string { return "A" }
```

Especifique o tipo se o tipo da expressão não corresponder exatamente ao tipo desejado:

```go
type myError struct{}
func (myError) Error() string { return "error" }
func F() myError { return myError{} }

var _e error = F()
// F retorna um objeto do tipo myError, mas queremos um error.
```

### 43 — Incorporação em Estruturas

Tipos incorporados devem estar no topo da lista de campos de uma estrutura, e deve haver uma linha em branco separando campos incorporados de campos regulares.

**Ruim:**
```go
type Client struct {
  version int
  http.Client
}
```

**Bom:**
```go
type Client struct {
  http.Client

  version int
}
```

A incorporação deve fornecer benefícios tangíveis. A incorporação **não deve**:
- Ser puramente estética ou orientada à conveniência.
- Dificultar a construção ou utilização dos tipos externos.
- Afetar os valores zero dos tipos externos.
- Expor funções ou campos não relacionados.
- Expor tipos não exportados.
- Afetar a semântica de cópia.
- Alterar a API ou semântica do tipo externo.

Exceção: Mutexes não devem ser incorporados, mesmo em tipos não exportados.

### 45 — nil é uma fatia válida

`nil` é uma fatia válida com comprimento 0. Isso significa que:

- Você não deve retornar explicitamente uma fatia de comprimento zero. Retorne `nil` em vez disso.

**Ruim:**
```go
if x == "" {
  return []int{}
}
```

**Bom:**
```go
if x == "" {
  return nil
}
```

- Para verificar se uma fatia está vazia, sempre use `len(s) == 0`. Não verifique `nil`.

**Ruim:**
```go
func isEmpty(s []string) bool {
  return s == nil
}
```

**Bom:**
```go
func isEmpty(s []string) bool {
  return len(s) == 0
}
```

- O valor zero (uma fatia declarada com `var`) pode ser usado imediatamente sem `make()`.

**Ruim:**
```go
nums := []int{}
if add1 { nums = append(nums, 1) }
if add2 { nums = append(nums, 2) }
```

**Bom:**
```go
var nums []int
if add1 { nums = append(nums, 1) }
if add2 { nums = append(nums, 2) }
```

### 47 — Evite Parâmetros Desnecessários

Parâmetros nus em chamadas de função podem prejudicar a legibilidade. Adicione comentários no estilo C (`/* ... */`) para os nomes dos parâmetros quando o significado deles não for óbvio.

**Ruim:**
```go
printInfo("foo", true, true)
```

**Bom:**
```go
printInfo("foo", true /* isLocal */, true /* done */)
```

Melhor ainda, substitua tipos `bool` nus por tipos personalizados:

```go
type Region int
const (
  UnknownRegion Region = iota
  Local
)

type Status int
const (
  StatusReady Status = iota + 1
  StatusDone
)

func printInfo(name string, region Region, status Status)
```

### 49 — Use Nomes de Campos para Inicializar Estruturas

Você deve quase sempre especificar os nomes dos campos ao inicializar estruturas. Isso agora é aplicado por [`go vet`](https://golang.org/cmd/vet/).

**Ruim:**
```go
k := User{"John", "Doe", true}
```

**Bom:**
```go
k := User{
    FirstName: "John",
    LastName: "Doe",
    Admin: true,
}
```

Exceção: Os nomes dos campos *podem* ser omitidos em tabelas de teste quando houver 3 ou menos campos.

```go
tests := []struct{
  op Operation
  want string
}{
  {Add, "add"},
  {Subtract, "subtract"},
}
```

### 51 — Use `var` para Estruturas com Valor Zero

Quando todos os campos de uma estrutura são omitidos em uma declaração, use a forma `var` para declarar a estrutura.

**Ruim:**
```go
user := User{}
```

**Bom:**
```go
var user User
```

Isso diferencia estruturas com valores zero daquelas com campos não nulos.

### 53 — Inicializando Mapas

Prefira `make(..)` para mapas vazios e mapas populados programaticamente. Isso torna a inicialização do mapa visualmente diferente da declaração.

**Ruim:**
```go
var (
  m1 = map[T1]T2{}
  m2 map[T1]T2
)
```

**Bom:**
```go
var (
  m1 = make(map[T1]T2)
  m2 map[T1]T2
)
```

Se o mapa contiver um conjunto fixo de elementos, use literais de mapas para inicializá-lo.

**Ruim:**
```go
m := make(map[T1]T2, 3)
m[k1] = v1
m[k2] = v2
m[k3] = v3
```

**Bom:**
```go
m := map[T1]T2{
  k1: v1,
  k2: v2,
  k3: v3,
}
```

A regra básica é usar literais de mapas ao adicionar um conjunto fixo de elementos durante a inicialização; caso contrário, use `make` (e especifique uma dica de tamanho se disponível).

### 55 — Nomeando Funções no Estilo Printf

Ao declarar uma função no estilo `Printf`, certifique-se de que o `go vet` pode detectá-la e verificar a string de formato. Isso significa que você deve usar nomes de função pré-definidos no estilo `Printf` se possível.

Se usar os nomes pré-definidos não for uma opção, termine o nome que você escolher com f: `Wrapf`, não `Wrap`.

```shell
go vet -printfuncs=wrapf,statusf
```

### 57 — Opções Funcionais

Opções funcionais são um padrão no qual você declara um tipo opaco `Option` que registra informações em alguma struct interna. Use esse padrão para argumentos opcionais em construtores e outras APIs públicas que você prevê precisar expandir, especialmente se você já tiver três ou mais argumentos nessas funções.

**Ruim:**
```go
func Open(addr string, cache bool, logger *zap.Logger) (*Connection, error) {
  // ...
}
```

**Bom:**
```go
type Option interface {
  // ...
}

func WithCache(c bool) Option { /* ... */ }
func WithLogger(log *zap.Logger) Option { /* ... */ }

func Open(addr string, opts ...Option) (*Connection, error) {
  // ...
}
```

A maneira sugerida de implementar esse padrão é com uma interface `Option` que possui um método não exportado, registrando opções em uma struct não exportada chamada `options`:

```go
type options struct {
  cache  bool
  logger *zap.Logger
}

type Option interface {
  apply(*options)
}

type cacheOption bool

func (c cacheOption) apply(opts *options) {
  opts.cache = bool(c)
}

func WithCache(c bool) Option {
  return cacheOption(c)
}

type loggerOption struct {
  Log *zap.Logger
}

func (l loggerOption) apply(opts *options) {
  opts.logger = l.Log
}

func WithLogger(log *zap.Logger) Option {
  return loggerOption{Log: log}
}

func Open(addr string, opts ...Option) (*Connection, error) {
  options := options{
    cache:  defaultCache,
    logger: zap.NewNop(),
  }

  for _, o := range opts {
    o.apply(&options)
  }
  // ...
}
```

## Ver Também

- [[go-style-guide|Go Style Guide]] — Catálogo completo de tópicos Go
- [[go-code-review|Go Code Review Checklist]] — Checklist sistemática de revisão
- [[go-linting|Go Linting]] — Configuração de golangci-lint
- [[go-interfaces|Go Interfaces]] — Interfaces e composição
- [[go-error-handling|Go Error Handling]] — Tratamento de erros
- [[go-concurrency|Go Concurrency]] — Concorrência e goroutines
- [[go-testing|Go Testing]] — Padrões de teste
- [[go-performance|Go Performance]] — Otimização e benchmarks
- [[go-naming|Go Naming]] — Convenções de nomes
- [[go-packages|Go Packages]] — Organização de pacotes
- [[go-functional-options|Functional Options]] — Padrão Functional Options
- [[references/go/effective-go|Effective Go]] — Guia canônico da linguagem
- [[references/go/go-wiki-code-review|Go Wiki Code Review]] — CodeReviewComments oficial