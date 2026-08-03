# Exemplos de Gherkin — Referência Completa

> Real-world examples of well-written `.feature` files in Gherkin, ready to use as templates or for quick reference.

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

**Highlights:**
- Use of `Background` for common data between scenarios
- Organization with `Rule` to group scenarios by behavior
- Coverage of happy path, edge case (no results), and refinement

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

**Highlights:**
- Named persona (`Alice`) for human context
- Coverage of success, failed password, and lockout by attempts
- Textual description of the feature's purpose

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

**Highlights:**
- Use of `Scenario Outline` with an `Examples` table to cover multiple cases
- Significant data illustrating different password strength levels
- Single scenario that tests all validation variations

## Side-by-Side Comparisons

### Declarative vs Imperative

| ❌ Imperative (Avoid) | ✅ Declarative (Prefer) |
|---|---|
| ```gherkin | ```gherkin |
| Scenario: User logs in | Scenario: User logs in successfully |
|   Given I am on the login page |   Given Alice has a valid account |
|   When I type "user@example.com" in the email field |   When Alice logs in with valid credentials |
|     And I type "password123" in the password field |   Then Alice sees her personalized dashboard |
|     And I press the "Submit" button | ``` |
|   Then I see "Welcome" on the home page | |
| ``` | |

**Why prefer declarative:**
- Focuses on **what** (behavior), not **how** (implementation)
- Doesn't leak UI details that change constantly
- Scenario is more readable for non-technical stakeholders
- Scenario is more resilient to interface changes

### Focused vs Multiple Behaviors

| ❌ Multiple Behaviors (Avoid) | ✅ Focused Scenarios (Prefer) |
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

**Why prefer focused scenarios:**
- Each scenario tests **exactly one** business rule
- Failures are easier to diagnose
- Scenarios are independent and reusable
- Readability and maintainability significantly better

## Summary of Best Practices

| Practice | Recommendation |
|---|---|
| **Language** | Declarative — describe the **behavior**, not the interaction |
| **Focus** | One behavior per scenario |
| **Data** | Meaningful names and realistic values |
| **Personas** | Use person names (`Alice`, `John`) for context |
| **Organization** | Use `Rule` to group scenarios by business rule |
| **Coverage** | Include happy path, edge case, and exception |
| **Common Data** | Use `Background` to configure invariant state |
| **Parametrized Scenarios** | Use `Scenario Outline` with `Examples` for variations |

*Source: `wiki/_raw/qa/gherkin-examples/Examples real-world examples gherkin.md` (raw source already ingested)*

## See Also

- Gherkin Syntax — Syntax used in the examples
- Gherkin Best Practices — Practices illustrated in the examples
- Cucumber Basics — How to automate these scenarios