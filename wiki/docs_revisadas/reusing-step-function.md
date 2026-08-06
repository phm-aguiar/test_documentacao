# Reusing Step Function

For **cucumber-style steps**, you should invoke the step function via `.call()` to pass the actual World:

```js
/**
 * Creates a todo item with the given text.
 * 
 * @this {World}
 * @param {string} text - The text content for the todo item
 */
const createTodo = When('I create todo {string}', async (text: string) => {
  await this.page.getByLabel('title').fill(text);
  await this.page.getByRole('button').click();
});

When('I create 2 todos {string} and {string}', async (text1: string, text2: string) => {
  await createTodo.call(this, text1);
  await createTodo.call(this, text2);
});
```

This approach ensures that the `createTodo` step function is reusable for creating multiple todo items.