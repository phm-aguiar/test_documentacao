# Writing Features

Write features in `*.feature` files using Gherkin syntax (see [Gherkin reference](https://cucumber.io/docs/gherkin/reference/#keywords)). All keywords are supported.

Example `sample.feature`:

```gherkin
@desktop
Feature: Playwright site

    @jira:123
    Scenario: Check title
        Given I open url "https://playwright.dev"
        When I click link "Get started"
        Then I see in title "Playwright"
```

Tags allow running a subset of tests using the `--tags` option with [tag expressions](https://cucumber.io/docs/cucumber/api/?lang=javascript#tag-expressions):

```bash
npx bddgen --tags "@desktop and not @slow" && npx playwright test
```

Since Playwright **1.42**, Gherkin tags are mapped to [Playwright tags](https://playwright.dev/docs/test-annotations#tag-tests).

You can also [access tags inside step definitions](#/writing-steps/bdd-fixtures?id=tags).

---

## Tags

Tags allow running a subset of tests using the `--tags` option with tag expressions:

```bash
npx bddgen --tags "@desktop and not @slow" && npx playwright test
```

Since Playwright **1.42**, Gherkin tags are mapped to Playwright tags, enabling more granular control over which tests run.

---

## Accessing Tags Inside Step Definitions

You can also access tags inside step definitions:

```gherkin
@desktop
Feature: Playwright site

    @jira:123
    Scenario: Check title
        Given I open url "https://playwright.dev"
        When I click link "Get started"
        Then I see in title "Playwright"

    @slow
    Step: @{tags} Click the button "{button}"
        # Code to handle the step goes here
```

In this example, only scenarios tagged with `@desktop` and not `@slow` will trigger the step definition for clicking the button.