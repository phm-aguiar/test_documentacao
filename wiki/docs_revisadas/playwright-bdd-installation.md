# Installation

You can install Playwright-BDD with different package managers:

## Npm

- **New project or existing project without Playwright:**
  Install Playwright and Playwright-BDD:
  ```bash
  npm i -D @playwright/test playwright-bdd
  ```
  Install Playwright [browsers](https://playwright.dev/docs/browsers):
  ```bash
  npx playwright install
  ```
- **Existing project with Playwright:**
  Install only Playwright-BDD:
  ```bash
  npm i -D playwright-bdd
  ```

Now you can start [writing BDD tests](#/getting-started/write-first-test).

## Pnpm

- **New project or existing project without Playwright:**
  Install Playwright and Playwright-BDD:
  ```bash
  pnpm i -D @playwright/test playwright-bdd
  ```
  Install Playwright [browsers](https://playwright.dev/docs/browsers):
  ```bash
  pnpm playwright install
  ```
- **Existing project with Playwright:**
  Install only Playwright-BDD:
  ```bash
  pnpm i -D playwright-bdd
  ```

Now you can start [writing BDD tests](#/getting-started/write-first-test).

## Yarn

**Important**: For [Yarn Plug'n'Play](https://yarnpkg.com/features/pnp) you need to add these lines to the `.yarnrc.yml`:

```yaml
packageExtensions: 
  playwright-bdd@*: 
    dependencies: 
      playwright: "*"
      playwright-core: "*"
```

Then proceed with installing packages.

- **New project or existing project without Playwright:**
  Install Playwright and Playwright-BDD:
  ```bash
  yarn add -D @playwright/test playwright-bdd
  ```
  Install Playwright [browsers](https://playwright.dev/docs/browsers):
  ```bash
  yarn playwright install
  ```
- **Existing project with Playwright:**
  Install only Playwright-BDD:
  ```bash
  yarn add -D playwright-bdd
  ```

Now you can start [writing BDD tests](#/getting-started/write-first-test).