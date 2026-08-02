---
resumo: "O texto descreve a implementação de dois fixturas (`ctx` e `ctxMap`) em um ambiente de teste usando Playwright-BDD, onde `ctx` mantém o contexto para cada arquivo de testes e `ctxMap` armazena todos os contextos e arquivos em um trabalhador. O uso desses fixturas permite que o contexto persista entre cenários."
---

#### Implementation

The implementation uses two fixtures:

- test-scoped `ctx`: holds context for the current file
- worker-scoped `ctxMap`: holds a map of all contexts and files in a worker
```ts
import { test as base, createBdd } from 'playwright-bdd';

// context shared between scenarios in a file
type Ctx = { page: Page };

export const test = base.extend<{ ctx: Ctx }, { ctxMap: Record<string, Ctx> }>({
  ctx: async ({ ctxMap }, use, testInfo) => {
    // get or init a context for the current file
    ctxMap[testInfo.file] = ctxMap[testInfo.file] || {};
    // pass context to scenarios as a `ctx` fixture
    await use(ctxMap[testInfo.file]);
  },
  ctxMap: [async ({}, use) => {
    const ctxMap: Record<string, Ctx> = {};
    await use(ctxMap);
    // cleanup all contexts on worker teardown
    for (const ctx of Object.values(ctxMap)) await ctx.page?.close();
  }, { scope: 'worker' }],
});

export const { Given, When, Then } = createBdd(test);
```

#### Usage

Now you can use `ctx` fixture in steps, it will persist between scenarios:

```ts
import { Given, When, Then } from "./fixtures";

Given("I am logged in as {string}", async ({ ctx, browser }, user: string) => {
  ctx.page = await browser.newPage();
  // ...perform login for user
});

When("I open profile page", async ({ ctx }) => {
  await ctx.page.getByRole("link", { name: "Profile" }).click();
});

Then("I see name {string}", async ({ ctx }, user: string) => {
  await expect(ctx.page.getByRole("header")).toContainText(user);
});
```

Note that steps do not use Playwright's built-in `page` fixture, as it is re-created for every scenario.