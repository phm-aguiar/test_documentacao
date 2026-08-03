# BDD Specification Process with Gherkin

## What is BDD?

**Behavior-Driven Development (BDD)** is a methodology to capture requirements that express feature behavior using real-world examples. It fills the gap between business stakeholders, developers, and testers by using shared language and concrete scenarios.

At the heart of BDD is the idea that **scenarios are recorded conversations**, not test scripts. They must be readable by product owners, developers, and testers equally.

## What is Gherkin?

**Gherkin** is a simple text language to write BDD scenarios using keywords like `Feature`, `Scenario`, `Given`, `When`, `Then`. It's human-readable, business-focused, and executable as automated tests.

### Basic Structure

```gherkin
Feature: User Login

  Scenario: Successful login with valid credentials
    Given the user is on the login page
    When the user enters valid credentials
    Then the user should be redirected to the dashboard
```

### Main Keywords

| Keyword | Purpose |
| :--- | :--- |
| `Feature` | High-level title and description of a functionality |
| `Scenario` | A specific, verifiable behavior |
| `Given` | Context / pre-condition |
| `When` | Action performed by the actor |
| `Then` | Observable result |
| `And` / `But` | Extension of Given/When/Then |
| `Background` | Shared pre-condition between all scenarios |
| `Scenario Outline` | Parametrized scenario with example table |
| `Rule` | Grouping of related scenarios by rule |
| `Examples:` | Data table for the Scenario Outline |
| `@tag` | Metadata for organization (e.g., `@smoke`, `@wip`) |

### Naming Convention

Use lowercase with underscores: `user_authentication.feature`, `shopping_cart_checkout.feature` — unless your project ecosystem dictates another rule.

## Gherkin Expert Workflow

The complete workflow of the Gherkin Expert agent follows these steps:

### 1. Understand the Feature
- Analyze business requirements, user stories, and domain context
- Identify actors, actions, and expected results
- Ask: "What behavior do we want to specify?"

### 2. Scan Existing Feature Files
- Review scenarios already written in the project
- Identify existing language patterns (domain ubiquitous language)
- Avoid duplication and terminological inconsistency

### 3. Write Scenarios
- Start with the **happy path**
- Add **error cases**
- Cover **edge cases**
- Include **boundary conditions**
- Each scenario should test **exactly one business rule**

### 4. Present to Requester
- Share scenarios for validation with stakeholders
- Confirm that the language is comprehensible by non-technical people
- Get approval before proceeding

### 5. Write / Append to Feature File
- Create a new `.feature` file or add to an existing one
- Follow structure: Background → Happy Path → Errors → Boundaries

### 6. Glossary Verification
- Review the terminology used in scenarios
- Ensure consistency with the domain ubiquitous language
- Update project glossary if necessary

### 7. Summary
- Document decisions made
- Record assumptions and limitations
- Update reference documentation

## Structuring Acceptance Criteria

When structuring acceptance criteria, follow this order:

```
1. Happy Path (happy path)
2. Error Cases (error cases)
3. Edge Cases (edge cases)
4. Boundaries (boundary conditions)
```

### Complete Example

```gherkin
Feature: Bank Transfer

  # 1. HAPPY PATH
  Scenario: Successful transfer between accounts
    Given that the client has a balance of R$ 1,000
    When the client transfers R$ 200 to another account
    Then the source account balance should be R$ 800
    And the destination account balance should be increased by R$ 200

  # 2. ERROR CASES
  Scenario: Transfer with insufficient funds
    Given that the client has a balance of R$ 50
    When the client tries to transfer R$ 100
    Then the transfer should be rejected
    And the client should see an insufficient funds message

  # 3. BOUNDARIES
  Scenario: Transfer of minimum allowed amount
    Given that the client has a balance of R$ 1,000
    When the client transfers R$ 0,01
    Then the transfer should be processed successfully

  Scenario: Transfer above daily limit
    Given that the daily transfer limit is R$ 5,000
    When the client tries to transfer R$ 5,001
    Then the transfer should be rejected
```

> **Golden Rule:** If you only have happy path scenarios, you haven't finished. Every `When` must have at least one scenario where it **fails**.

## Empirical Evidence

### Gherkin-only vs English-only: +26% on Behavioral Tasks

A controlled experiment (N=3 agent consensus, recipe executor task) demonstrated that Gherkin specifications produce **measurably superior** results compared to descriptions in English for behavioral requirements.

| Prompt Variant | Average Score | vs. English |
| :--- | :--- | :--- |
| English only | 0.713 | — |
| **Gherkin only** | **0.898** | **+26%** |
| Gherkin + English | 0.842 | +18% |
| Gherkin + Acceptance | 0.856 | +20% |

**Key findings:**

1. **Gherkin-only** is the most effective variant for behavioral requirements (0.898)
2. Unlike TLA+ (where hybrid combination degrades), Gherkin+English **also improves** over English-only
3. Pure formal specification still outperforms any hybrid combination

**Source:** `experiments/hive_mind/gherkin_v2_recipe_executor/` (Issue #3939 of the formal specifications integration roadmap)

## Common Anti-Patterns

### 1. Scenarios Testing Implementation

```gherkin
# BAD — tests UI, not behavior
Then a div with class "error" should be visible
And the HTTP status should be 422

# GOOD — tests behavior
Then I should see an error message explaining the problem
```

### 2. Too Many Steps

> If a scenario has more than 7-8 steps, it's probably testing multiple behaviors. **Split it.**

### 3. Incidental Details

```gherkin
# BAD — irrelevant details
Given a user named "João Silva" with email "joao@exemplo.com" created on "2024-01-15"

# GOOD — only what matters
Given a registered user
```

### 4. Absence of Error Scenarios

> If you only have happy path scenarios, you **haven't finished**. Every `When` needs at least one failure scenario.

### 5. Dependency Between Scenarios

```gherkin
# BAD — depends on another scenario
Scenario: Login after registration
  Given the previous registration scenario was executed

# GOOD — self-sufficient
Scenario: Login after registration
  Given that I am a registered user
```


## Tri-Path Judgment System (PromptWriter)

The agent **prompt-writer** (part of the Gherkin Expert ecosystem) uses a three-path judgment system to decide when to formalize specifications. The default is **always English-only** — formal specifications (Gherkin or TLA+) only enter when complexity justifies it.

### Path 1: English-Only (DEFAULT)

Use for most tasks. No formal specification required.

- Simple CRUD or sequential value transformations
- UI layout, styling, configuration changes
- Requirements where the hard part is domain knowledge, not state space
- Internal utilities with a single developer as audience
- Direct bug fixes with obvious behavior

### Path 2: Gherkin/BDD Scenarios

Consider when behavioral complexity is high. **Evidence:** gherkin_only AVG=0.898 vs english 0.713 (+26%) for behavioral requirements (N=3 agent consensus).

- Multi-step complex flows with many edge cases
- Multi-actor scenarios (user does X, system responds Y, admin sees Z)
- Business rules with combinatorial conditions
- Acceptance criteria that stakeholders need to validate
- Features where "what is 'done'" is ambiguous in English

### Path 3: TLA+ Formal Predicates

Consider when concurrency or safety invariants are the concern. **Evidence:** TLA+ 0.86 vs english 0.57 (+51%) for concurrent systems (experiment #3497).

- Multiple actors/agents modifying shared state concurrently
- "Never" / "Always" / "Eventually" invariants at system level
- Protocol correction with ordering or atomicity requirements
- State machines with non-obvious valid transitions
- Distributed protocols (fan-out/merge, quorum, timeout handling)

### Judgment Indicators (NOT rules)

- If the hard part is **"what does 'done' look like?"** → consider Gherkin
- If the hard part is **"what should always/never be true?"** → consider TLA+
- If the hard part **is neither of the two** → English is sufficient
- When in doubt, start with English. Update if proven insufficient.

## Gherkin Expert Ecosystem

The Gherkin Expert is a subsystem with multiple artifacts that work together to integrate formal specifications into the development pipeline:

| Artifact | Type | Purpose |
| :--- | :--- | :--- |
| `gherkin-expert` skill | Skill definition | Activates when user mentions Gherkin/BDD/Given-When-Then |
| `gherkin-expert` agent | Agent persona | Specialist in Gherkin syntax, scenario design, domain modeling |
| `prompt-writer` agent | Agent persona | Classifies requirements (EXECUTABLE vs DOCUMENTATION) + judges need for formal specification (tri-path) |
| `bdd-gherkin-specification` skill | Skill definition | Umbrella skill with reference resources (syntax, best-practices, examples, anti-patterns, organization) |

### Gherkin Expert Agent — Competencies

The Gherkin Expert agent persona covers:
1. **Writing Gherkin specifications** — Feature/Scenario/Given/When/Then, Background, Scenario Outline
2. **Designing scenarios** — one behavior per scenario, declarative over imperative, domain language
3. **Structuring acceptance criteria** — happy path → error cases → edge cases → boundaries
4. **Domain modeling through scenarios** — Given reveals roles, When reveals commands, Then reveals events
5. **AI Prompt Improvement** — empirical evidence that Gherkin specifications produce better code

### PromptWriter Agent — Tri-Path in Practice

The prompt-writer follows a mandatory sequence before generating any prompt:

1. **Task Classification** (MANDATORY) — Classify as EXECUTABLE, DOCUMENTATION, or AMBIGUOUS
2. **Complexity Assessment** (MANDATORY) — TRIVIAL (<10 lines), SIMPLE (10-50), COMPLEX (50+)
3. **Specification Language Judgment** — Apply tri-path to decide English vs Gherkin vs TLA+
4. **Template-based Prompt Generation** — Apply correct template (Feature, Bug Fix, Refactoring)
5. **Quality Validation** — Completeness Check + Clarity Check + Consistency Check (minimum 80%)

## References

- [Cucumber Documentation](https://cucumber.io/docs/)
- ["Writing Better Gherkin" — Cucumber Blog](https://cucumber.io/blog/bdd/writing-better-gherkin/)
- *Specification by Example* — Gojko Adzic
- *BDD in Action* — John Ferguson Smart
- *Cucumber Reference* — [https://cucumber.io/docs/gherkin/reference/](https://cucumber.io/docs/gherkin/reference/)
- Experiments: `experiments/hive_mind/gherkin_v2_recipe_executor/`
- Issue #3939: Formal specifications integration roadmap

## Summary in One Line

> **BDD + Gherkin transform ambiguous requirements into executable, human-readable specifications that are 26% more effective than natural language for generating quality behavioral code.**

## See Also

- Gherkin Syntax — Reference syntax
- Gherkin Best Practices — Anti-patterns and best practices
- Gherkin Examples — Well-written scenario examples
- Cucumber Basics — Automating the scenarios
- TDD Methodology — Complement: BDD defines what, TDD defines how