---
resumo: "Playwright-BDD é configurado no arquivo de configuração do Playwright, onde você passa opções para `defineBddConfig()`, que retorna um caminho de diretório (`testDir`) onde os arquivos de teste serão gerados. Todas as rotas relativas são resolvidas a partir da localização do arquivo de configuração."
---

## Configuration

> [List of available options](#/configuration/options).

Playwright-BDD is configured in the Playwright config file, e.g. `playwright.config.ts|js`. You pass options to `defineBddConfig()`, that returns a `testDir` output path, where test files will be generated.

Example:

```ts
// playwright.config.ts
import { defineConfig } from '@playwright/test';
import { defineBddConfig } from 'playwright-bdd';

const testDir = defineBddConfig({
  features: 'features/**/*.feature',
  steps: 'steps/**/*.ts',
  // ...other playwright-bdd options
});

export default defineConfig({
  testDir,
  // ...other playwright options
});
```

All relative paths are resolved from the config file location.