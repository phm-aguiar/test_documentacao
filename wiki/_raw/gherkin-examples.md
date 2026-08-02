---
resumo: "O texto apresenta exemplos de arquivos `.feature` em Gherkin para um cenário de busca de produtos, incluindo funcionalidades como busca por nome do produto, categoria, tratamento de resultados sem correspondência e refinamento dos resultados."
---

# Exemplos de Gherkin — Referência Completa

> Exemplos reais e bem escritos de arquivos `.feature` em Gherkin, prontos para usar como templates ou consulta rápida.

base_confidence: 0.5

## Product Search

```gherkin
Feature: Product Search
  As a customer
  I want to search for products
  So that I can quickly find items I'm interested in purchasing

  Background:
    Given the product catalog contains the following items:
      | name              | category    | price   |
      | Wireless Mouse    | Electronics | $25.99  |
      | Desk Lamp         | Furniture   | $45.00  |
      | Coffee Mug        | Kitchen     | $12.99  |
      | Laptop Stand      | Electronics | $35.99  |

  Rule: Search returns matching products

    Scenario: Search by product name
      When the customer searches for "Mouse"
      Then the search results show "Wireless Mouse"
        And 1 product is returned

    Scenario: Search by category
      When the customer searches for "Electronics"
      Then the search results show 2 products
        And both products are in the Electronics category

  Rule: Search handles no results gracefully

    Scenario: Search with no matching products
      When the customer searches for "Telescope"
      Then no products are returned
        And a helpful message states "No products found"
        And search suggestions are provided

  Rule: Search can be refined

    Scenario: Filter search results by price range
      Given the customer has searched for "Electronics"
      When the customer applies a price filter of $20-$30
      Then only "Wireless Mouse" is shown in results
```

**Destaques:**
- Uso de `Background` para dados comuns entre cenários
- Organização com `Rule` para agrupar cenários por comportamento
- Cobertura de fluxo feliz, borda (sem resultados) e refinamento

base_confidence: 0.5

## User Login

```gherkin
Feature: User Login
  As a registered user
  I want to log into my account
  So that I can access my personalized dashboard

  This feature ensures secure access to user accounts
  and provides proper error handling for authentication failures.

  Scenario: User logs in successfully
    Given Alice has a valid account
    When Alice logs in with valid credentials
    Then Alice sees her personalized dashboard

  Scenario: User logs in with incorrect password
    Given Alice has a valid account
    When Alice attempts to log in with an incorrect password
    Then Alice sees an error message "Invalid credentials"
      And Alice remains on the login page

  Scenario: User account is locked after multiple failed attempts
    Given Alice has a valid account
    When Alice fails to log in 5 times consecutively
    Then Alice's account is temporarily locked
      And Alice sees a message "Account locked. Try again in 15 minutes"
```

**Destaques:**
- Personagem nomeado (`Alice`) para dar contexto humano
- Cobertura de sucesso, falha de senha e bloqueio por tentativas
- Descrição textual do propósito da *feature*

base_confidence: 0.5

## Password Validation

```gherkin
Feature: Password Validation

  Scenario Outline: Password strength requirements
    Given a user is registering an account
    When the user enters password "<password>"
    Then the system displays "<message>"
      And the password is marked as "<status>"

    Examples:
      | password    | message                          | status   |
      | abc         | Too short (minimum 8 characters) | invalid  |
      | abcdefgh    | No numbers or special characters | weak     |
      | Abcd123!    | Good password                    | valid    |
      | P@ssw0rd!   | Strong password                  | strong   |
```

**Destaques:**
- Uso de `Scenario Outline` com tabela de `Examples` para cobrir múltiplos casos
- Dados significativos que ilustram diferentes níveis de força de senha
- Cenário único que testa todas as variações de validação

base_confidence: 0.5

## Comparações Lado a Lado

### Declarativo vs Imperativo

| ❌ Imperativo (Evitar) | ✅ Declarativo (Preferir) |
|---|---|
| ```gherkin | ```gherkin |
| Scenario: User logs in | Scenario: User logs in successfully |
|   Given I am on the login page |   Given Alice has a valid account |
|   When I type "user@example.com" in the email field |   When Alice logs in with valid credentials |
|     And I type "password123" in the password field |   Then Alice sees her personalized dashboard |
|     And I press the "Submit" button | ``` |
|   Then I see "Welcome" on the home page | |
| ``` | |

**Por que preferir o declarativo:**
- Foca no **o quê** (comportamento), não no **como** (implementação)
- Não vaza detalhes de UI que mudam constantemente
- Cenário mais legível para stakeholders não-técnicos
- Cenário mais resiliente a mudanças de interface

base_confidence: 0.5

### Focused vs Multiple Behaviors

| ❌ Múltiplos Comportamentos (Evitar) | ✅ Cenários Focados (Preferir) |
|---|---|
| ```gherkin | ```gherkin |
| Scenario: Coupon application | Scenario: User with valid coupon receives discount |
|   Given a user has coupons |   Given a user has a valid 10% off coupon |
|   When the user applies a valid coupon |   When the user applies the coupon at checkout |
|   Then the discount is applied |   Then the order total is reduced by 10% |
|   When the user applies an expired coupon | |
|   Then an error is shown | Scenario: User with expired coupon sees error |
|   # This tests two different behaviors! |   Given a user has an expired coupon |
| ``` |   When the user applies the coupon at checkout |
| |   Then an error message states "Coupon has expired" |
| | ``` |

**Por que preferir cenários focados:**
- Cada cenário testa **exatamente uma** regra de negócio
- Falhas são mais fáceis de diagnosticar
- Cenários são independentes e reutilizáveis
- Legibilidade e manutenção significativamente melhores

base_confidence: 0.5

## Boas Práticas Resumidas

| Prática | Recomendação |
|---|---|
| **Linguagem** | Declarativa — descreva o **comportamento**, não a interação |
| **Foco** | Um comportamento por cenário |
| **Dados** | Nomes e valores significativos e reais |
| **Personas** | Use nomes de pessoas (`Alice`, `John`) para dar contexto |
| **Organização** | Use `Rule` para agrupar cenários por regra de negócio |
| **Cobertura** | Inclua fluxo feliz, borda e exceção |
| **Dados comuns** | Use `Background` para configurar estado invariável |
| **Cenários parametrizados** | Use `Scenario Outline` com `Examples` para variações |

---
base_confidence: 0.5

*Fonte: `wiki/_raw/qa/gherkin-examples/Examples real-world examples gherkin.md` (fonte bruta já ingerida)*

## Ver Também

- Gherkin Syntax — Sintaxe usada nos exemplos
- Gherkin Best Practices — Práticas ilustradas nos exemplos
- Cucumber Basics — Como automatizar estes cenários