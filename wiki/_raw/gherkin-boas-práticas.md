---
resumo: "O Gherkin é uma linguagem de especificação por exemplo que ajuda os desenvolvedores e stakeholders a entenderem facilmente requisitos de negócio. A Regra de Ouro do Gherkin sugere escrever cenários em português claro, evitando termos técnicos desnecessários e focando na compreensão do negócio."
---

# Gherkin — Boas Práticas

> *Escreva cenários que qualquer pessoa do negócio consiga ler. Gherkin é especificação por exemplo — a clareza vem primeiro.*

base_confidence: 0.5

## 1. Uma Regra de Ouro

> **Escreva para o Product Manager, não para o Programador.**

Cenários devem ser legíveis por qualquer pessoa que entenda o domínio do negócio — não apenas por desenvolvedores. Evite nomes de classes, verbos HTTP, operações de banco de dados ou identificadores internos.

**Muito técnico:** ❌

```gherkin
Given o InventoryService marca "SKU-7731" com stock_status = OUT_OF_STOCK
When o StockEventPublisher dispara um LOW_STOCK_EVENT para a fila
Then a linha na tabela `inventory` para "SKU-7731" tem available_qty = 0
```

**Legível para o negócio:** ✅

```gherkin
Given um produto que vendeu sua última unidade
When o nível de estoque chega a zero
Then o produto deve aparecer como "Fora de estoque" na página do catálogo
```

> A Regra de Ouro do Gherkin é simples: **trate os outros leitores como você gostaria de ser tratado.** Crie arquivos de feature que todos consigam compreender facilmente.

base_confidence: 0.5

### 3 a 5 Passos por Cenário

A média ideal: **1-2 `Given`, 1 `When`, 1-2 `Then`.** Se um cenário precisa de mais de 5 passos, geralmente está testando demais ou embutindo setup que pertence a um `Background` ou a um passo nomeado.

**Como encurtar:**

| Problema | Solução |
|---|---|
| Setup repetido entre cenários | Mover para `Background` |
| Múltiplas ações num cenário | Dividir em cenários separados |
| Asserções de outro cenário | Mover para o cenário correto |

base_confidence: 0.5

### Background para Configuração Compartilhada

Se todo cenário de um arquivo começa com os mesmos passos `Given`, mova-os para um bloco `Background`. Isso reduz duplicação e destaca as partes únicas de cada cenário.

```gherkin
Background:
  Given um membro da biblioteca com conta ativa
  And ele não tem empréstimos em atraso

Scenario: Membro pega um livro disponível emprestado
  When ele retira "A Biblioteca da Meia-Noite"
  Then o livro deve aparecer em seus empréstimos ativos

Scenario: Membro renova um empréstimo que vence amanhã
  Given ele tem "A Biblioteca da Meia-Noite" com vencimento amanhã
  When ele solicita uma extensão de 14 dias
  Then a data de vencimento deve ser estendida em 14 dias
```

> Mantenha o `Background` curto — idealmente **abaixo de 4 passos**. Se precisar de um background longo, talvez o arquivo de feature esteja cobrindo áreas demais.

base_confidence: 0.5

### Rules para Agrupar Cenários Relacionados

Quando uma feature tem regras de negócio distintas, use blocos `Rule` para agrupar cenários relacionados. Isso explicita a política sendo especificada.

```gherkin
Feature: Devolução de itens

  Rule: Devoluções são aceitas dentro do prazo

    Scenario: Cliente devolve um item dentro de 30 dias da compra
      ...

    Scenario: Cliente não pode devolver um item após 30 dias
      ...

  Rule: Reembolsos refletem o método de pagamento original

    Scenario: Reembolso é creditado no cartão original
      ...

    Scenario: Compras como presente são reembolsadas como crédito na loja
      ...
```

base_confidence: 0.5

### Then Observa Resultados, Não Internos

Passos `Then` devem descrever **o que um usuário ou sistema pode observar** — não o que aconteceu no banco, qual função foi chamada ou qual é o estado interno.

**Testando internos:** ❌

```gherkin
Then a tabela `orders` deve ter uma linha com `status = "cancelado"`
Then o OrderService deve ter chamado `releaseReservedStock()`
Then a chave redis `cart:789` deve ser deletada
```

**Observando resultados:** ✅

```gherkin
Then o status do pedido deve mostrar como "Cancelado"
Then os itens cancelados devem voltar ao estoque
Then o carrinho do cliente deve estar vazio
```

> Se você precisa verificar estado interno, considere se essa verificação pertence a um **teste unitário** em vez de um cenário Gherkin.

base_confidence: 0.5

### Cenários Dependentes

**Problema:** Cenários que dependem de cenários anteriores terem executado primeiro. Isso torna a ordem de execução relevante, impede execução paralela e causa falhas em cascata difíceis de diagnosticar.

❌ **Ruim:**
```gherkin
Scenario: Vendedor cria um anúncio
  Given o painel do vendedor
  When ele preenche o formulário do produto e envia
  Then o anúncio deve aparecer no catálogo

Scenario: Vendedor edita o anúncio
  # Depende de "Vendedor cria um anúncio" ter executado primeiro!
  When ele atualiza o preço no anúncio do cenário anterior
  Then o catálogo deve mostrar o preço atualizado
```

✅ **Melhor:**
```gherkin
Scenario: Vendedor edita o preço de um anúncio existente
  Given um vendedor com um anúncio publicado para "Sabonete Artesanal" a R$ 40,00
  When ele atualiza o preço para R$ 47,50
  Then o catálogo deve mostrar o novo preço de R$ 47,50
```

> Cada cenário deve configurar **suas próprias pré-condições** nos passos `Given`.

base_confidence: 0.5

### Passos Vagos

**Problema:** Passos tão genéricos que poderiam significar qualquer coisa. Dificulta diagnosticar falhas e reutilizar cenários.

❌ **Ruim:**
```gherkin
Given o sistema está no estado certo
When a coisa acontece
Then deve funcionar
```

✅ **Melhor:**
```gherkin
Given um vendedor cuja conta foi suspensa por falta de pagamento
When ele tenta publicar um novo anúncio
Then ele deve ver "Sua conta precisa estar em situação regular para publicar anúncios"
```

> Nomeie passos para descrever um **estado ou ação específica e observável**. Evite "a coisa", "ele", "o estado", "funciona corretamente".

base_confidence: 0.5

### Misturar Setup e Ação no Given/When

**Problema:** Passos `Given` devem estabelecer pré-condições — não devem executar ações que estão sob teste. Quando `Given` faz demais, o cenário obscurece o que está sendo testado de fato.

❌ **Ruim:**
```gherkin
Scenario: Cliente vê histórico de reservas após fazer uma reserva
  Given o cliente navega até a página de reservas e reserva uma mesa para "14 de Setembro"
  When ele abre seu histórico de reservas
  Then ele deve ver "14 de Setembro" em suas reservas futuras
```

✅ **Melhor:**
```gherkin
Scenario: Cliente vê histórico de reservas após fazer uma reserva
  Given um cliente que tem uma reserva confirmada para "14 de Setembro"
  When ele abre seu histórico de reservas
  Then ele deve ver "14 de Setembro" em suas reservas futuras
```

> `Given` **configura o estado**. `When` **descreve a única ação** sendo testada.

base_confidence: 0.5

### Given com Asserções (Assertion-Heavy Given)

**Problema:** Passos `Given` que incluem asserções (verificar se algo é verdade antes do teste executar) em vez de apenas configurar estado. Asserções pertencem ao `Then`.

❌ **Ruim:**
```gherkin
Given o evento está publicado e as vendas de ingressos estão abertas e o local está confirmado
And há lugares disponíveis e o participante tem um método de pagamento válido
When ele compra um ingresso
Then o ingresso deve ser emitido
```

✅ **Melhor:**
```gherkin
Given um evento publicado com ingressos disponíveis
When um cliente com método de pagamento válido compra um ingresso
Then o ingresso deve ser emitido
```

> Mantenha o `Given` focado: descreva o **estado do mundo no início do cenário**, não asserções sobre ele.

base_confidence: 0.5

### Dados Genéricos ou sem Significado

**Problema:** Usar dados de teste sem significado (produto1, item2) torna os cenários mais difíceis de entender. BDD é especificação por exemplo — os dados devem apoiar a natureza descritiva dos cenários.

❌ **Ruim:**
```gherkin
Given produto1 custa R$ 129,99
  And produto2 custa R$ 29,99
When o usuário adiciona itens
Then o total está correto
```

✅ **Melhor:**
```gherkin
Given um produto "Mouse Sem Fio" com preço de R$ 129,99
  And um produto "Cabo USB" com preço de R$ 29,99
When o usuário adiciona ambos os produtos ao carrinho
Then o total do carrinho é R$ 159,98
```

base_confidence: 0.5

### Acoplamento com UI

**Problema:** Cenários atrelados a elementos específicos de UI (botões, campos, dropdowns) são frágeis e quebram quando a interface muda.

❌ **Ruim (acoplado à UI):**
```gherkin
Scenario: Usuário filtra produtos
  Given o usuário está na página de produtos
  When o usuário clica no dropdown de preço
    And seleciona "R$ 250 - R$ 500" no menu suspenso
    And clica no botão "Aplicar Filtro"
  Then a grade de produtos atualiza
    And exibe produtos na faixa de preço
```

✅ **Melhor (focado em comportamento):**
```gherkin
Scenario: Usuário filtra produtos por preço
  Given o catálogo de produtos contém itens em várias faixas de preço
  When o usuário aplica um filtro de preço de R$ 250 a R$ 500
  Then apenas produtos entre R$ 250 e R$ 500 são exibidos
```

base_confidence: 0.5

## 5. Dicas de Revisão

Ao revisar cenários Gherkin — seus ou de outras pessoas — use estas perguntas como guia:

### 📝 Clareza e Legibilidade

- [ ] Uma pessoa não-técnica do negócio conseguiria entender este cenário?
- [ ] O nome do cenário conta a história sem precisar ler os passos?
- [ ] Os dados usados são significativos e realistas (não "produto1", "item2")?
- [ ] O tempo verbal é presente ("é exibida"), não futuro ("será exibida")?
- [ ] A perspectiva é consistente em terceira pessoa?

### 🎯 Escopo e Foco

- [ ] Cada cenário testa **exatamente um comportamento**?
- [ ] O cenário tem entre 3 e 5 passos? (máximo 5-7 em casos excepcionais)
- [ ] Se há mais de um `When`, os comportamentos deveriam ser separados?
- [ ] O arquivo de feature tem menos de 20 cenários? Senão, deveria ser dividido?

### 🧱 Estrutura

- [ ] Setup repetido entre cenários foi movido para um `Background`?
- [ ] O `Background` tem menos de 4 passos?
- [ ] Variações de dados usam `Scenario Outline` em vez de cenários duplicados?
- [ ] Regras de negócio distintas estão agrupadas com `Rule`?
- [ ] Tags estão sendo usadas consistentemente?

### 🚫 Evitando Anti-Patterns

- [ ] Não há linguagem técnica (nomes de classes, HTTP, SQL, APIs internas)?
- [ ] Nenhum cenário depende de outro cenário ter executado primeiro?
- [ ] `Then` observa resultados observáveis, não internos do sistema?
- [ ] `Given` apenas configura estado — não contém asserções nem ações sob teste?
- [ ] Nenhum passo é vago ou genérico ("a coisa acontece", "funciona corretamente")?
- [ ] Cenários descrevem **o que** o sistema faz, não **como** ele implementa?
- [ ] Não há acoplamento com elementos específicos de UI (botões, campos, dropdowns)?

### 🔄 Declarativo vs Imperativo

- [ ] Os passos estão no estilo declarativo (comportamento) ou imperativo (cliques, digitação)?
- [ ] Um iniciante no projeto entenderia o valor de negócio do cenário?

base_confidence: 0.5

> **Lembre-se:** BDD é uma prática de **colaboração** primeiro. Escreva cenários **com** as partes interessadas do negócio, não **para** elas. Trate seus arquivos `.feature` como **documentação viva** — mantenha-os atualizados conforme o sistema evolui.

## Ver Também

- Gherkin Syntax — Referência completa da sintaxe
- Gherkin Examples — Exemplos que aplicam as boas práticas
- BDD Spec Process — Anti-padrões e design de cenários