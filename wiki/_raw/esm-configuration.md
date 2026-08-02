---
resumo: "O texto explica como configurar e executar projetos em modo ECMAScript Modules (ESM) usando Playwright-BDD e Playwright, destacando a necessidade de configurações específicas em `package.json` e `tsconfig.json`, além de fornecer exemplos práticos."
---

## ESM

Your project runs in [ESM](https://nodejs.org/api/esm.html) if:

- `package.json` contains `"type": "module"`
- `tsconfig.json` contains `"module": "ESNext"`

Since Playwright-BDD **v7** and Playwright **v1.41**, you can run tests in ESM with a regular command:

```
npx bddgen && npx playwright test
```

You can check out a fully working ESM project in [examples](https://github.com/vitalets/playwright-bdd/tree/main/examples/esm).