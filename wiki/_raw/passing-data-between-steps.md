---
resumo: "Este documento explica como passar dados entre etapas em testes BDD usando Playwright. Apresenta exemplos de como usar fixtures para compartilhar contexto entre diferentes etapas."
---

#### For TypeScript users

You can define the type of `ctx` as `Record<string, any>` or make it more strict:

```ts
type Ctx = {
  newTapPromise: Promise<Page> 
};

export const test = base.extend<{ ctx: Ctx }>({
  ctx: async ({}, use) => {
    const ctx = {} as Ctx;
    await use(ctx);
  },
});

export const { Given, When, Then } = createBdd(test);
```

#### Cucumber-style

In Cucumber-style steps, use `this` to write and read data between steps:

```js
import { Given, When, Then } from './fixtures';

When('I click the link', async function () {
  this.newTapPromise = this.context.waitForEvent('page');
  await this.page.getByRole('link').click();
});

Then('new tab is opened', async function () {
  const newTab = await this.newTapPromise;
  await expect(newTab).toHaveTitle(/.*checkout/);
});
```
