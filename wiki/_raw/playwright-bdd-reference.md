---
resumo: "Playwright BDD é uma ferramenta que permite a execução de testes Behavior-Driven Development (BDD) usando a sintaxe Gherkin com Playwright Test. Ele transforma arquivos `.feature` em testes Playwright através do comando `bddgen`, e oferece opções para configurar arquivos de recursos, definições de passos, importação de instâncias de teste personalizadas e suporte a múltiplos idiomas Gherkin."
---

# Playwright BDD — Referência Completa

Playwright BDD permite executar testes BDD em sintaxe Gherkin com Playwright Test. As *feature files* `.feature` são transformadas em arquivos de teste Playwright via `bddgen`.

base_confidence: 0.5

## Instalação

```bash
# Instalar playwright-bdd
npm install -D playwright-bdd

# Ou com versão específica do Playwright
npm install -D playwright-bdd @playwright/test
```

base_confidence: 0.5

## Opções de Configuração

### `features` — Arquivos Feature

```typescript
// Padrão único
features: 'features/**/*.feature',

// Múltiplos padrões
features: [
  'features/**/*.feature',
  'specs/**/*.feature',
],

// Incluir/Excluir
features: {
  include: 'features/**/*.feature',
  exclude: 'features/**/skip-*.feature',
},
```

### `steps` — Step Definitions

```typescript
// Padrão único
steps: 'steps/**/*.ts',

// Múltiplos padrões
steps: [
  'steps/**/*.ts',
  'features/**/*.steps.ts',
],

// Mistura JS/TS
steps: [
  'steps/**/*.ts',
  'steps/**/*.js',
],
```

### `importTestFrom` — Importar Test Instance Customizada

```typescript
defineBddConfig({
  features: 'features/**/*.feature',
  steps: 'steps/**/*.ts',
  importTestFrom: 'steps/fixtures.ts', // arquivo que exporta test + createBdd
});
```

### `language` — Idioma Gherkin

```typescript
defineBddConfig({
  features: 'features/**/*.feature',
  steps: 'steps/**/*.ts',
  language: 'de', // Alemão: Gegeben, Wenn, Dann
});
```

Idiomas suportados: `en` (padrão), `de`, `fr`, `es`, `ru` e muitos outros.

### `quotes` — Estilo de Aspas nos Arquivos Gerados

```typescript
quotes: 'single',  // 'single' | 'double' | 'backtick'
```

### `verbose` — Modo Verboso

```typescript
verbose: true,
```

base_confidence: 0.5

## Integração com Playwright Config Completa

```typescript
// playwright.config.ts
import { defineConfig, devices } from '@playwright/test';
import { defineBddConfig } from 'playwright-bdd';

const testDir = defineBddConfig({
  features: 'features/**/*.feature',
  steps: 'steps/**/*.ts',
  importTestFrom: 'steps/fixtures.ts',
});

export default defineConfig({
  testDir,
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 2 : 0,
  workers: process.env.CI ? 1 : undefined,
  reporter: [
    ['html'],
    ['json', { outputFile: 'test-results/results.json' }],
  ],
  use: {
    baseURL: 'http://localhost:3000',
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
  },
  projects: [
    {
      name: 'chromium',
      use: { ...devices['Desktop Chrome'] },
    },
    {
      name: 'firefox',
      use: { ...devices['Desktop Firefox'] },
    },
    {
      name: 'webkit',
      use: { ...devices['Desktop Safari'] },
    },
  ],
  webServer: {
    command: 'npm run start',
    url: 'http://localhost:3000',
    reuseExistingServer: !process.env.CI,
  },
});
```

base_confidence: 0.5

## Parâmetros

### `{string}` — Texto entre aspas

```typescript
Given('the user name is {string}', async ({}, name: string) => {
  console.log(name); // "John"
});
```

### `{int}` — Número inteiro

```typescript
When('I wait {int} seconds', async ({}, seconds: number) => {
  await page.waitForTimeout(seconds * 1000);
});
```

### `{float}` — Número decimal

```typescript
Then('the price is {float}', async ({}, price: number) => {
  console.log(price); // 19.99
});
```

### `{word}` — Palavra única (sem espaços)

```typescript
Given('I am on the {word} page', async ({ page }, pageName: string) => {
  await page.goto(`/${pageName}`);
});
```

base_confidence: 0.5

## Custom Parameter Types

Defina tipos de parâmetro reutilizáveis com `defineParameterType`:

```typescript
// steps/parameters.ts
import { defineParameterType } from 'playwright-bdd';

defineParameterType({
  name: 'color',
  regexp: /red|green|blue/,
  transformer: (s) => s,
});

defineParameterType({
  name: 'boolean',
  regexp: /true|false/,
  transformer: (s) => s === 'true',
});

defineParameterType({
  name: 'date',
  regexp: /\d{4}-\d{2}-\d{2}/,
  transformer: (s) => new Date(s),
});
```

### Uso

```typescript
import { createBdd } from 'playwright-bdd';
import './parameters'; // Importa as definições

const { Given, When, Then } = createBdd();

When('I select the {color} theme', async ({ page }, color: string) => {
  await page.getByRole('button', { name: color }).click();
});

Then('dark mode is {boolean}', async ({ page }, enabled: boolean) => {
  if (enabled) {
    await expect(page.locator('body')).toHaveClass(/dark/);
  }
});
```

base_confidence: 0.5

## Page Object Model (POM)

### Definindo um Page Object

```typescript
// pages/TodoPage.ts
import { Page, Locator, expect } from '@playwright/test';

export class TodoPage {
  readonly page: Page;
  readonly input: Locator;
  readonly list: Locator;
  readonly items: Locator;

  constructor(page: Page) {
    this.page = page;
    this.input = page.getByPlaceholder('What needs to be done?');
    this.list = page.getByRole('list');
    this.items = page.getByTestId('todo-item');
  }

  async goto() { await this.page.goto('/todos'); }
  async addTodo(text: string) {
    await this.input.fill(text);
    await this.input.press('Enter');
  }
  async removeTodo(text: string) {
    const item = this.items.filter({ hasText: text });
    await item.hover();
    await item.getByRole('button', { name: 'Delete' }).click();
  }
  async toggleTodo(text: string) {
    const item = this.items.filter({ hasText: text });
    await item.getByRole('checkbox').click();
  }
  async expectTodoCount(count: number) {
    await expect(this.items).toHaveCount(count);
  }
  async expectTodoVisible(text: string) {
    await expect(this.items.filter({ hasText: text })).toBeVisible();
  }
  async clearAll() {
    const count = await this.items.count();
    for (let i = count - 1; i >= 0; i--) {
      await this.items.nth(i).hover();
      await this.items.nth(i).getByRole('button', { name: 'Delete' }).click();
    }
  }
}
```

### Integrando com Steps

```typescript
// steps/fixtures.ts
import { test as base, createBdd } from 'playwright-bdd';
import { TodoPage } from '../pages/TodoPage';

export const test = base.extend<{ todoPage: TodoPage }>({
  todoPage: async ({ page }, use) => {
    await use(new TodoPage(page));
  },
});

export const { Given, When, Then } = createBdd(test);
```

```typescript
// steps/todo.steps.ts
import { Given, When, Then } from './fixtures';

Given('I am on the todo page', async ({ todoPage }) => {
  await todoPage.goto();
});

When('I add {string} to my todos', async ({ todoPage }, text: string) => {
  await todoPage.addTodo(text);
});

Then('I should see the todo {string}', async ({ todoPage }, text: string) => {
  await todoPage.expectTodoVisible(text);
});
```

base_confidence: 0.5

## Data Tables

Tabelas no Gherkin são recebidas como `DataTable` (do `@cucumber/cucumber`).

### Tabela Simples (lista)

```gherkin
When I add the following todos:
  | Buy milk  |
  | Buy bread |
  | Buy eggs  |
```

```typescript
import { DataTable } from '@cucumber/cucumber';

When('I add the following todos:', async ({ todoPage }, table: DataTable) => {
  const todos = table.raw().flat();
  for (const todo of todos) {
    await todoPage.addTodo(todo);
  }
});
```

### Tabela com Cabeçalhos

```gherkin
When I create users:
  | name  | email           | role  |
  | Alice | alice@test.com  | admin |
  | Bob   | bob@test.com    | user  |
```

```typescript
When('I create users:', async ({ page }, table: DataTable) => {
  const users = table.hashes();
  for (const user of users) {
    await page.getByLabel('Name').fill(user.name);
    await page.getByLabel('Email').fill(user.email);
    await page.getByLabel('Role').selectOption(user.role);
    await page.getByRole('button', { name: 'Create' }).click();
  }
});
```

### Tabela Vertical (chave-valor)

```gherkin
When I fill the form:
  | Name     | John Doe         |
  | Email    | john@example.com |
  | Password | secret123        |
```

```typescript
When('I fill the form:', async ({ page }, table: DataTable) => {
  const data = table.rowsHash();
  await page.getByLabel('Name').fill(data.Name);
  await page.getByLabel('Email').fill(data.Email);
  await page.getByLabel('Password').fill(data.Password);
});
```

### Métodos do `DataTable`

| Método          | Descrição                                           |
|-----------------|-----------------------------------------------------|
| `raw()`         | Matriz 2D de strings (linhas × colunas)             |
| `hashes()`      | Array de objetos (cabeçalho → valor)                |
| `rows()`        | Array de arrays, sem cabeçalho                      |
| `rowsHash()`    | Objeto chave-valor (2 colunas, 1ª é chave, 2ª valor) |

base_confidence: 0.5

## Compartilhamento de Estado entre Steps

Use **fixtures customizadas** como um "mundo" (world/context) para compartilhar dados entre steps do mesmo cenário.

```typescript
// steps/fixtures.ts
import { test as base, createBdd } from 'playwright-bdd';

type World = {
  currentUser?: { id: string; name: string };
  createdItems: string[];
};

export const test = base.extend<{ world: World }>({
  world: async ({}, use) => {
    await use({ createdItems: [] });
  },
});

export const { Given, When, Then } = createBdd(test);
```

```typescript
// steps/user.steps.ts
import { Given, When, Then } from './fixtures';

Given('I am logged in as {string}', async ({ page, world }, name: string) => {
  world.currentUser = { id: '123', name };
  await page.goto('/login');
});

When('I create an item {string}', async ({ world }, item: string) => {
  world.createdItems.push(item);
});

Then('I should see my items', async ({ page, world }) => {
  for (const item of world.createdItems) {
    await expect(page.getByText(item)).toBeVisible();
  }
});
```

base_confidence: 0.5

## Execução

### Gerar Arquivos de Teste

```bash
npx bddgen
```

Gera os arquivos `.spec.js` em `.features-gen/` a partir dos `.feature`.

### Executar Testes

```bash
npx playwright test
```

### Combinar Geração + Execução

```bash
npx bddgen && npx playwright test
```

### Watch Mode (Desenvolvimento)

Terminal 1 — regenera ao alterar arquivos:

```bash
npx bddgen --watch
```

Terminal 2 — executa testes continuamente:

```bash
npx playwright test --watch
```

base_confidence: 0.5

## Troubleshooting

### Steps Não Encontrados

1. Verifique se os padrões em `steps` correspondem à estrutura de diretórios.
2. Confira digitação no texto do step (Gherkin × step definition).
3. Certifique-se de que os arquivos de step estão incluídos na configuração `steps`.
4. Execute `npx bddgen export` para listar todos os steps registrados.

### Erros de Importação

1. Verifique se o caminho em `importTestFrom` está correto.
2. Garanta que o arquivo exporta `test` e as funções `{ Given, When, Then }`.
3. Confira se a configuração TypeScript inclui os arquivos de step.

### Erros de Geração (bddgen)

1. Valide a sintaxe dos arquivos `.feature`.
2. Verifique se existem step definitions para todos os steps usados.
3. Ative `verbose: true` na configuração para detalhes.
4. Confira todos os imports nos arquivos de step.

base_confidence: 0.5

## Boas Práticas

1. **Organize por domínio** — Agrupe features e steps por área de negócio.
2. **Use fixtures** — Compartilhe lógica de setup via fixtures do Playwright, não em steps imperativos.
3. **Steps atômicos** — Uma ação por step definition.
4. **Steps reutilizáveis** — Escreva steps genéricos que funcionam em múltiplos cenários.
5. **Steps declarativos** — Descreva o **que** fazer, não **como** fazer.
    - ✅ `Given I am logged in as an admin`
    - ❌ `Given I navigate to "/login"` + `And I type "admin@test.com"`
6. **Nomes significativos** — `Scenario: Logged-in user can add items to wishlist`, não `Scenario: Test 1`.
7. **Cenários independentes** — Cada cenário deve funcionar isoladamente, sem depender de estado de cenários anteriores.
8. **TypeScript** — Use TypeScript para type safety nos steps.
9. **CI/CD** — Execute `npx bddgen` antes dos testes no pipeline.
10. **Documentação** — Exporte steps com `npx bddgen export` para referência da equipe.
11. **Paralelismo** — Deixe o Playwright gerenciar a execução paralela.
12. **Limpeza** — Adicione `.features-gen/` ao `.gitignore`.
13. **Assertions com Playwright** — Use `expect` do Playwright, com auto-wait e retry embutidos.
14. **Skip condicional** — Use `test.skip()` dentro de steps para pular baseado em condições (ex.: browser).

```typescript
// Skip condicional por browser
Given('I am on a supported browser', async ({ browserName }) => {
  if (browserName === 'webkit') {
    test.skip(true, 'Feature not supported on WebKit');
  }
});
```

base_confidence: 0.5

> **Fonte:** Documentação oficial do [playwright-bdd](https://github.com/vitalets/playwright-bdd).

## Ver Também

- Gherkin Syntax — Sintaxe usada nos testes
- Gherkin Best Practices — Boas práticas para cenários E2E
- Cucumber Basics — Framework BDD clássico (alternativa)
- QA Overview — Estratégia de QA no framework SDD
- [[synthesis/playwright-bdd×cucumber|Playwright BDD × Cucumber]] — Quando usar cada ferramenta e como se complementam