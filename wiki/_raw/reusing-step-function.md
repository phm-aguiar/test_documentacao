---
resumo: "Guia sobre como reutilizar funções de etapa em testes BDD usando Playwright-BDD, compartilhando funcionalidades comuns."
---

#### Passing World

For **cucumber-style steps**, you should invoke the step function via `.call()` to pass the actual World:

```js
/**
 * Creates a todo item with the given text.
 * 
 * @this {World}
 * @param {string} text - The text content for the todo item
 */
const createTodo = When('I create todo {string}', async function (text: string) {
  await this.page.getByLabel('title').fill(text);
  await this.page.getByRole('button').click();
});

When('I create 2 todos {string} and {string}', async function (text1: string, text2: string) {
  await createTodo.call(this, text1);
  await createTodo.call(this, text2);
});
```
