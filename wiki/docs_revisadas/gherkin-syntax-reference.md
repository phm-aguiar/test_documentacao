# Gherkin Syntax — Complete Reference

## Basic Feature File Structure

Each `.feature` file contains **exactly one** `Feature`. Features can contain scenarios optionally grouped by `Rule`.

```gherkin
# language: en
Feature: Short Title of the Feature
  A longer description of the feature.
  Can span multiple lines.

  Background:
    Given shared pre-condition for all scenarios

  Rule: Business rule grouping (optional, Gherkin 6+)

    Scenario: Scenario name
      Given some pre-condition
      When an action happens
      Then an expected result

    Scenario: Another scenario
      Given some pre-condition
      When a different action happens
      Then a different result
```

## The Given-When-Then Structure

The notation Given-When-Then is considered one of the best for ensuring that a specification is comprehensive and precise.

### GIVEN — Context / Pre-conditions

Defines the initial state before the action occurs.

```gherkin
Given the user is logged in
Given the shopping cart contains 3 items
Given there exists a post titled "My First Post"
Given the user has a premium subscription
```

### WHEN — Action / Event

The action that triggers the behavior to be tested.

```gherkin
When the user clicks the "Complete Purchase" button
When the user submits the registration form
When the user searches for "vintage camera"
When a new comment is posted
```

### THEN — Expected Result

Defines the conditions that determine if the test passed or failed.

```gherkin
Then the user sees a confirmation message
Then the shopping cart is empty
Then the search results are displayed
Then the comment appears at the top of the list
```

### AND / BUT — Additional Steps

Use `And` and `But` to add conditions without repeating Given/When/Then.

```gherkin
Given the user is on the login page
  And the user has a valid account
When the user enters correct credentials
  And clicks the "Login" button
Then the user sees the dashboard
  And the username appears in the header
  But the admin panel is not visible
```

## Background — Shared Setup

The `Background` allows defining setup criteria that will be used by all scenarios of the feature. These criteria are defined once and executed before each scenario.

```gherkin
Feature: Bank Account Withdrawals

  Background:
    Given a client named "João" has an account
      And João's account balance is R$ 500
      And the ATM has enough money

  Scenario: Successful withdrawal within balance
    When João requests R$ 100
    Then the ATM releases R$ 100
      And João's account balance is R$ 400

  Scenario: Withdrawal exceeds balance
    When João requests R$ 600
    Then the ATM displays "Insufficient funds"
      And João's account balance remains R$ 500
```

**When to use Background:**
- Multiple scenarios share the same setup steps
- Reduces repetition between scenarios
- Makes scenarios more focused on unique behavior

## Rule — Grouping by Business Rule (Gherkin 6+)

The purpose of the `Rule` keyword is to represent a business rule that must be implemented. A `Rule` groups several scenarios that belong to this business rule.

```gherkin
Feature: Account Access Control

  Rule: Free users can only access free content
    Scenario: Free user views free article
      Given a user with a free subscription
      When the user accesses a free article
      Then the article is displayed

    Scenario: Free user tries to access premium content
      Given a user with a free subscription
      When the user tries to access a premium article
      Then the user sees an upgrade prompt

  Rule: Premium users can access all content
    Scenario: Premium user views any article
      Given a user with a premium subscription
      When the user accesses any article
      Then the article is displayed
```

## Internationalization (i18n)

Gherkin supports writing scenarios in various languages. To use translated keywords, add the `# language: xx` header as the **first line** of the `.feature` file.

```gherkin
# language: pt
Funcionalidade: Table Reservation
  Clients can reserve a table at the restaurant.

  Cenário: Client reserves an available table
    Dado uma mesa disponível no "September 14th" at 7pm for 2 people
    Quando o cliente reserva para 2 pessoas às 19h
    Então a reserva deve ser confirmada
```

### Common Language Codes

| Code | Language      | Keyword Feature (example) |
|------|---------------|---------------------------|
| `en` | English       | `Feature:` _(default)_     |
| `pt` | Portuguese    | `Funcionalidade:`         |
| `fr` | French        | `Fonctionnalité:`         |
| `es` | Spanish       | `Característica:`         |
| `de` | German        | `Funktionalität:`         |
| `it` | Italian       | `Funzionalità:`           |
| `ja` | Japanese      | `フィーチャ:`             |
| `zh-CN`| Chinese (Simplified) | `功能:`        |
| `nl` | Dutch         | `Functionaliteit:`        |
| `ru` | Russian       | `Функционал:`             |

> For the complete list of supported languages and keyword translations, see the [Cucumber i18n reference](https://cucumber.io/docs/gherkin/languages/).

## Directory Organization

There is no single correct structure. Below are common patterns.

### Simple (flat) — Single directory

```
features/
  search.feature
  listings.feature
  bookings.feature
  reviews.feature
```

Works well for small projects or with a limited set of features.

### Medium (grouped by area) — Subdirectories by area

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

Works well for medium-sized projects. Facilitates running all specs of an area.

### Large (mirroring application modules)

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

Works well when the application has delimited contexts or clear domain modules.

### For New Projects

1. **Choose a root directory.** `features/` at the project root is the most common standard. `test/features/` or `spec/features/` if the project has an existing convention.
2. **Start flat.** Do not create subdirectories for 3 feature files. Introduce subdirectories when the flat list becomes difficult to navigate (~8-10 files).
3. **Establish naming early.** Lowercase with hyphens (`feature-name.feature`) is a safe standard. Commit to a style from the start.
4. **Establish tags early.** Decide on `@smoke`, `@critical`, `@wip` before the project has 50 scenarios — retroacting tags is painful.

### When to Create vs. When to Add to an Existing File

**Add to an existing file when:**
- The new scenarios belong to a feature that already has a `.feature` file
- The behavior is a variation of what's already there (e.g., adding another `Rule` block or more lines of `Scenario Outline`)
- The file isn't too large (~ < 15-20 scenarios)

**Create a new file when:**
- No existing file covers this feature area
- The new behavior is conceptually distinct from any existing file
- The closest file is already large enough that adding more would hurt readability

> **Golden Rule:** Treat other readers the way you'd like to be treated. Write scenarios that anyone on the team — business stakeholders, developers, testers — can understand without technical knowledge.

## References

- [Cucumber Gherkin Documentation](https://cucumber.io/docs/gherkin/)
- [Gherkin i18n — Complete list of languages](https://cucumber.io/docs/gherkin/languages/)
- [Cucumber Best Practices](https://cucumber.io/docs/bdd/best-practices/)

## See Also

- Gherkin Best Practices — How to write quality scenarios
- Gherkin Examples — Ready-to-use examples
- BDD Spec Process — Complete flow of the Gherkin Expert