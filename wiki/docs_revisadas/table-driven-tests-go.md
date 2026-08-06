# Table-Driven Tests em Go

## Por que table-driven?
- Um único loop de teste executa todos os cenários.
- Adicionar um novo caso = adicionar uma linha na tabela.
- `t.Run()` isolou cada subteste (falha de um não para os outros).
- Fácil de ler e manter.

## Estrutura

```go
func TestXxx(t *testing.T) {
    tests := []struct {
        name    string    // nome do subteste
        // campos de entrada...
        // campos de saída esperada...
    }{
        {name: "caso 1", ...},
        {name: "caso 2", ...},
    }
    for _, tt := range tests {
        t.Run(tt.name, func(t *testing.T) {
            // executa e compara
        })
    }
}
```

## Convenções Go

- Arquivo: `xxx_test.go`
- Pacote: o mesmo do código (ou `xxx_test` para teste externo)
- Função: `TestXxx(t *testing.T)`
- Benchmark: `BenchmarkXxx(b *testing.B)`
- Exemplo: `ExampleXxx()` (aparece no godoc)

## Comandos

```bash
go test ./...           # todos os pacotes
go test -v ./...        # verbose
go test -run TestXxx    # filtra por nome
go test -cover ./...    # cobertura
```

---

Este documento foi gerado automaticamente a partir do arquivo `table-driven-tests-go.md`. Se houver mais conteúdo ou detalhes necessários, por favor, forneça-os.