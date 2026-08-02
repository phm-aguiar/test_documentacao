---
resumo: "O texto explica como criar passos em cucumber-style usando a função `.call()` para acessar o contexto global (`World`) e invocar funções de maneira assíncrona."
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