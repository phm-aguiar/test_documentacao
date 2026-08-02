---
resumo: "O texto descreve um conjunto de 'edge cases' (casos limite ou atípicos) a serem considerados em diferentes tipos de dados e operações para garantir a robustez e segurança de sistemas. Ele fornece uma lista de exemplos específicos que devem ser testados, como entradas vazias, valores extremos, divisões por zero, entre outros."
---

# Edge Cases — Checklist

## Checklist por tipo de entrada

### Strings
- [ ] Vazia ("")
- [ ] Muito longa (> 1000 chars)
- [ ] Caracteres especiais (\n, \t, unicode)
- [ ] Apenas espacos
- [ ] SQL injection / XSS (se relevante)

### Inteiros
- [ ] Zero
- [ ] Positivo pequeno (1)
- [ ] Negativo pequeno (-1)
- [ ] Maximo (math.MaxInt)
- [ ] Minimo (math.MinInt)

### Slices/Arrays
- [ ] Vazio (nil ou []T{})
- [ ] Um elemento
- [ ] Muitos elementos
- [ ] Elementos duplicados

### Ponteiros/Interfaces
- [ ] nil

### Erros
- [ ] Erro retornado por funcao interna
- [ ] Erro de validacao
- [ ] Erro de timeout/context

## Checklist por operacao

### Divisao
- [ ] Divisor zero
- [ ] Dividendo zero
- [ ] Numeros negativos
- [ ] Resultado fracionario

### Validacao
- [ ] Campo obrigatorio ausente
- [ ] Formato invalido
- [ ] Valor fora do range
- [ ] Valor duplicado (unicidade)