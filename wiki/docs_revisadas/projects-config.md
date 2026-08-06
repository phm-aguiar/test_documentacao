# projects-config.md

## Projects

You can utilize Playwright-BDD with multiple Playwright projects.

## Shared feature files

If all projects share the same set of feature files, you can define a single `testDir` option at the root level of the config:

```ts
import { defineConfig, devices } from '@playwright/test';
import { defineBddConfig } from 'playwright-bdd';

const testDir = defineBddConfig({
  features: 'features/**/*.feature',
  steps: 'steps/**/*.ts',
});

export default defineConfig({
  testDir,
  projects: [
    {
      name: 'chromium',
      use: { ...devices['Desktop Chrome'] },
    },
    {
      name: 'firefox',
      use: { ...devices['Desktop Firefox'] },
    },
  ],
});
```

## Different feature files

If projects utilize different sets of feature files, you should define a separate `testDir` for each project:

```ts
import { defineConfig } from '@playwright/test';
import { defineBddConfig } from 'playwright-bdd';

export default defineConfig({
  projects: [
    {
      name: 'project-one',
      testDir: defineBddConfig({
        outputDir: '.features-gen/one',
        features: 'project-one/**/*.feature',
        steps: 'project-one/steps/**/*.ts',
      }),
    },
    {
      name: 'project-two',
      testDir: defineBddConfig({
        outputDir: '.features-gen/two',
        features: 'project-two/**/*.feature',
        steps: 'project-two/steps/**/*.ts',
      }),
    },
  ],
});
```

Please note that you should also set a unique `outputDir` for each project to avoid conflicts.

For convenience, there is a helper function [`defineBddProject()`](#/api?id=definebddproject). In addition to the standard BDD config, it accepts a project name and automatically sets `outputDir` based on that name. The function returns an object `{ name, testDir }`, which can be merged into the project config with the spread operator.

```ts
import { defineConfig } from '@playwright/test';
import { defineBddProject } from 'playwright-bdd';

export default defineConfig({
  projects: [
    {
      ...defineBddProject({
        name: 'project-one',
        features: 'project-one/**/*.feature',
        steps: 'project-one/steps/**/*.ts',
      }),
    },
    {
      ...defineBddProject({
        name: 'project-two',
        features: 'project-two/**/*.feature',
        steps: 'project-two/steps/**/*.ts',
      }),
    },
  ],
});
```

## Non-BDD projects

You can have non-BDD projects within the same Playwright config. Just ensure that each non-BDD project has its own `testDir`.

A typical use case is an **authentication setup project**. See [Authentication](#/guides/authentication) for a full guide.

---

Note: The above configuration assumes you are using TypeScript and have already imported necessary modules like `defineConfig` from `@playwright/test`. Adjust as needed based on your environment.