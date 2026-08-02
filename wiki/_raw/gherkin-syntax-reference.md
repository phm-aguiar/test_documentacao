---
resumo: "O Gherkin é uma linguagem usada para escrever especificações de comportamento em testes automatizados. A estrutura básica inclui 'Feature', 'Rule', 'Scenario' e os passos Given, When, Then para descrever o contexto, ação e resultado esperado."
---

# Sintaxe Gherkin — Referência Completa

base_confidence: 0.5

## Estrutura Básica de um Feature File

Cada arquivo `.feature` contém **exatamente uma** `Feature`. As features podem conter cenários (scenarios) agrupados opcionalmente por `Rule`.

```gherkin
# language: en
Feature: Título Curto da Feature
  Uma descrição mais longa da feature.
  Pode abranger múltiplas linhas.

  Background:
    Given pré-condição compartilhada para todos os cenários

  Rule: Agrupamento de regra de negócio (opcional, Gherkin 6+)

    Scenario: Nome do cenário
      Given alguma pré-condição
      When uma ação acontece
      Then um resultado esperado

    Scenario: Outro cenário
      Given alguma pré-condição
      When uma ação diferente acontece
      Then um resultado diferente
```

base_confidence: 0.5

## A Estrutura Given-When-Then

A notação Given-When-Then é considerada uma das melhores para garantir que uma especificação seja abrangente e precisa.

### GIVEN — Contexto / Pré-condições

Define o estado inicial antes da ação acontecer.

```gherkin
Given o usuário está logado
Given o carrinho de compras contém 3 itens
Given existe um post intitulado "Meu Primeiro Post"
Given o usuário tem uma assinatura premium
```

### WHEN — Ação / Evento

A ação que dispara o comportamento a ser testado.

```gherkin
When o usuário clica no botão "Finalizar Compra"
When o usuário submete o formulário de registro
When o usuário busca por "câmera vintage"
When um novo comentário é postado
```

### THEN — Resultado Esperado

Define as condições que determinam se o teste passou ou falhou.

```gherkin
Then o usuário vê uma mensagem de confirmação
Then o carrinho de compras está vazio
Then os resultados da busca são exibidos
Then o comentário aparece no topo da lista
```

### AND / BUT — Passos Adicionais

Use `And` e `But` para adicionar condições sem repetir Given/When/Then.

```gherkin
Given o usuário está na página de login
  And o usuário tem uma conta válida
When o usuário insere credenciais corretas
  And clica no botão "Entrar"
Then o usuário vê o dashboard
  And o nome do usuário aparece no cabeçalho
  But o painel de administração não está visível
```

base_confidence: 0.5

## Background — Setup Compartilhado

O `Background` permite definir critérios de setup que serão usados por todos os cenários da feature. Estes critérios são definidos uma vez e executados antes de cada cenário.

```gherkin
Feature: Saques em Conta Bancária

  Background:
    Given um cliente chamado "João" tem uma conta
      And o saldo da conta do João é R$ 500
      And o caixa eletrônico tem dinheiro suficiente

  Scenario: Saque bem-sucedido dentro do saldo
    When João solicita R$ 100
    Then o caixa eletrônico libera R$ 100
      And o saldo da conta do João é R$ 400

  Scenario: Saque excede o saldo
    When João solicita R$ 600
    Then o caixa eletrônico exibe "Saldo insuficiente"
      And o saldo da conta do João permanece R$ 500
```

**Quando usar Background:**
- Múltiplos cenários compartilham os mesmos passos de setup
- Reduz repetição entre cenários
- Torna os cenários mais focados no comportamento único

base_confidence: 0.5

## Rule — Agrupamento por Regra de Negócio (Gherkin 6+)

O propósito da keyword `Rule` é representar uma regra de negócio que deve ser implementada. Uma `Rule` agrupa vários cenários que pertencem a esta regra de negócio.

```gherkin
Feature: Controle de Acesso à Conta

  Rule: Usuários gratuitos só podem acessar conteúdo gratuito
    Scenario: Usuário gratuito visualiza artigo gratuito
      Given um usuário com assinatura gratuita
      When o usuário acessa um artigo gratuito
      Then o artigo é exibido

    Scenario: Usuário gratuito tenta acessar conteúdo premium
      Given um usuário com assinatura gratuita
      When o usuário tenta acessar um artigo premium
      Then o usuário vê um prompt de upgrade

  Rule: Usuários premium podem acessar todo o conteúdo
    Scenario: Usuário premium visualiza qualquer artigo
      Given um usuário com assinatura premium
      When o usuário acessa qualquer artigo
      Then o artigo é exibido
```

base_confidence: 0.5

## Internacionalização (i18n)

Gherkin suporta a escrita de cenários em diversos idiomas. Para usar keywords traduzidas, adicione o cabeçalho `# language: xx` como **primeira linha** do arquivo `.feature`.

```gherkin
# language: pt
Funcionalidade: Reserva de Mesa
  Clientes podem reservar uma mesa no restaurante.

  Cenário: Cliente reserva mesa disponível
    Dado uma mesa disponível no "14 de setembro" às 19h para 2 pessoas
    Quando o cliente reserva para 2 pessoas às 19h
    Então a reserva deve ser confirmada
```

### Códigos de Idioma Comuns

| Código | Idioma      | Keyword Feature (exemplo) |
|--------|-------------|---------------------------|
| `en`   | Inglês      | `Feature:` _(padrão)_     |
| `pt`   | Português   | `Funcionalidade:`         |
| `fr`   | Francês     | `Fonctionnalité:`         |
| `es`   | Espanhol    | `Característica:`         |
| `de`   | Alemão      | `Funktionalität:`         |
| `it`   | Italiano    | `Funzionalità:`           |
| `ja`   | Japonês     | `フィーチャ:`             |
| `zh-CN`| Chinês (Simplificado) | `功能:`        |
| `nl`   | Holandês    | `Functionaliteit:`        |
| `ru`   | Russo       | `Функционал:`             |

> Para a lista completa de idiomas suportados e traduções de keywords, consulte a [referência i18n do Cucumber](https://cucumber.io/docs/gherkin/languages/).

base_confidence: 0.5

## Organização de Diretórios

Não existe uma estrutura única e correta. Abaixo estão os padrões mais comuns.

### Simples (plano) — Um único diretório

```
features/
  search.feature
  listings.feature
  bookings.feature
  reviews.feature
```

Funciona bem para projetos pequenos ou com conjunto limitado de features.

### Médio (agrupado por área) — Subdiretórios por área

```
features/
  catalogue/
    listings.feature
    search.feature
    reviews.feature
  bookings/
    reservations.feature
    cancellations.feature
    availability.feature
  account/
    profile.feature
    notifications.feature
```

Funciona bem para projetos de médio porte. Facilita executar todos os specs de uma área.

### Grande (espelhando módulos da aplicação)

```
features/
  discovery/
    search/
    recommendations/
  marketplace/
    listings/
    pricing/
  transactions/
    bookings/
    payments/
    refunds/
```

Funciona bem quando a aplicação tem contextos delimitados ou módulos de domínio claros.

### Para Projetos Novos

1. **Escolha um diretório raiz.** `features/` na raiz do projeto é o padrão mais comum. `test/features/` ou `spec/features/` se o projeto tiver uma convenção existente.
2. **Comece plano.** Não crie subdiretórios para 3 arquivos de feature. Introduza subdiretórios quando a lista plana ficar difícil de navegar (~8-10 arquivos).
3. **Estabeleça nomenclatura cedo.** Lowercase com hífens (`feature-name.feature`) é um padrão seguro. Comprometa-se com um estilo desde o início.
4. **Estabeleça tags cedo.** Decida por `@smoke`, `@critical`, `@wip` antes que o projeto tenha 50 cenários — retroagir tags é doloroso.

### Quando Criar vs. Quando Adicionar a um Arquivo Existente

**Adicione a um arquivo existente quando:**
- Os novos cenários pertencem a uma feature que já tem um arquivo `.feature`
- O comportamento é uma variação do que já está lá (ex.: adicionar outro bloco `Rule` ou mais linhas de `Scenario Outline`)
- O arquivo não está muito grande (~ < 15-20 cenários)

**Crie um novo arquivo quando:**
- Nenhum arquivo existente cobre esta área de feature
- O novo comportamento é conceitualmente distinto de qualquer arquivo existente
- O arquivo mais próximo já é grande o suficiente para que adicionar mais prejudicaria a legibilidade

base_confidence: 0.5

> **Regra de Ouro:** Trate os outros leitores como você gostaria de ser tratado. Escreva cenários que qualquer pessoa do time — stakeholders de negócio, desenvolvedores, testadores — possa entender sem conhecimento técnico.

---
base_confidence: 0.5

## Referências

- [Cucumber Gherkin Documentation](https://cucumber.io/docs/gherkin/)
- [Gherkin i18n — Lista completa de idiomas](https://cucumber.io/docs/gherkin/languages/)
- [Cucumber Best Practices](https://cucumber.io/docs/bdd/best-practices/)

## Ver Também

- Gherkin Best Practices — Como escrever cenários de qualidade
- Gherkin Examples — Exemplos prontos para consulta
- BDD Spec Process — Fluxo completo do Gherkin Expert