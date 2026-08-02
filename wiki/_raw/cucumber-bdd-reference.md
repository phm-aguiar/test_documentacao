---
resumo: "O texto explica a metodologia Behavior-Driven Development (BDD) usando a ferramenta Cucumber para automatizar exemplos escritos em linguagem natural. O BDD incentiva colaboração entre desenvolvedores, QA e stakeholders de negócios através de especificações executáveis que servem como documentação viva, fomentando uma linguagem de domínio compartilhada."
---

# Cucumber & BDD — Referência Completa

## Core Concepts

### Behavior-Driven Development (BDD)

BDD é uma metodologia ágil que incentiva colaboração entre desenvolvedores, QA e stakeholders de negócio através de exemplos concretos escritos em linguagem natural. Cucumber é a ferramenta mais popular para automatizar esses exemplos.

**Princípios-chave:**

- **Living Documentation**: Features servem como especificações executáveis
- **Colaboração**: Escrito por devs, testers e stakeholders
- **Ubiquitous Language**: Terminologia de domínio consistente
- **Exemplos sobre Regras**: Exemplos concretos esclarecem requisitos
- **Automação**: Cenários são testes automatizados

base_confidence: 0.5

### Scenario Outlines

Use `Scenario Outline` com `Examples` para testar o mesmo comportamento com dados diferentes:

```gherkin
Scenario Outline: Login com diferentes tipos de usuário
  Given que estou na página de login
  When eu faço login como "<user_type>"
  Then devo ver o dashboard "<dashboard>"
  And devo ter permissões "<permissions>"

  Examples:
    | user_type | dashboard | permissions    |
    | admin     | Admin     | full_access    |
    | user      | User      | limited_access |
    | guest     | Public    | read_only      |
```

base_confidence: 0.5

## Step Definitions

Step definitions são o "glue" entre os cenários Gherkin e o código de automação.

### JavaScript / TypeScript (Cucumber.js)

```javascript
const { Given, When, Then } = require('@cucumber/cucumber');

Given('que estou na página de login', async function () {
  await this.page.goto('/login');
});

When('eu insiro credenciais válidas', async function () {
  await this.page.fill('#username', 'testuser');
  await this.page.fill('#password', 'password123');
});

Then('eu devo estar logado', async function () {
  const welcomeMessage = await this.page.textContent('.welcome');
  expect(welcomeMessage).toContain('Welcome, testuser');
});
```

### Java (Cucumber-JVM)

```java
import io.cucumber.java.en.*;
import static org.junit.Assert.*;

public class LoginSteps {

  @Given("que estou na página de login")
  public void i_am_on_login_page() {
    driver.get("http://example.com/login");
  }

  @When("eu insiro credenciais válidas")
  public void i_enter_valid_credentials() {
    driver.findElement(By.id("username")).sendKeys("testuser");
    driver.findElement(By.id("password")).sendKeys("password123");
  }

  @Then("eu devo estar logado")
  public void i_should_be_logged_in() {
    String welcome = driver.findElement(By.className("welcome")).getText();
    assertTrue(welcome.contains("Welcome, testuser"));
  }
}
```

### Ruby

```ruby
Given('que estou na página de login') do
  visit '/login'
end

When('eu insiro credenciais válidas') do
  fill_in 'username', with: 'testuser'
  fill_in 'password', with: 'password123'
end

Then('eu devo estar logado') do
  expect(page).to have_content('Welcome, testuser')
end
```

base_confidence: 0.5

### Expressões Regulares

Use regex para matching mais flexível:

```javascript
// Match: "I wait 5 seconds", "I wait 10 seconds"
When(/^eu aguardo (\d+) segundos?$/, async function (seconds) {
  await this.page.waitForTimeout(seconds * 1000);
});

// Match: "I should see a success message", "I should see an error message"
Then(/^eu devo ver (?:uma|um) mensagem de (sucesso|erro)$/, async function (type) {
  const message = await this.page.textContent(`.${type}-message`);
  expect(message).toBeTruthy();
});
```

base_confidence: 0.5

### Doc Strings

Passe texto multi-linha para steps:

```gherkin
Scenario: Enviar formulário de contato
  Given que estou na página de contato
  When eu envio uma mensagem:
    """
    Olá equipe de suporte,

    Tenho uma pergunta sobre meu pedido #12345.

    Atenciosamente,
    João Silva
    """
  Then devo ver uma mensagem de confirmação
```

```javascript
When('eu envio uma mensagem:', async function (messageText) {
  await this.page.fill('#message', messageText);
  await this.page.click('#submit');
});
```

base_confidence: 0.5

## Hooks

Configure e limpe estado do teste com hooks:

```javascript
const { Before, After, BeforeAll, AfterAll } = require('@cucumber/cucumber');

BeforeAll(async function () {
  // Executa uma vez ANTES de todos os cenários
  await startTestServer();
});

Before(async function () {
  // Executa antes de CADA cenário
  this.browser = await launchBrowser();
  this.page = await this.browser.newPage();
});

// Hook com tag — executa apenas para cenários com @database
Before({ tags: '@database' }, async function () {
  await this.db.clear();
});

After(async function () {
  // Executa depois de CADA cenário
  await this.browser.close();
});

AfterAll(async function () {
  // Executa uma vez DEPOIS de todos os cenários
  await stopTestServer();
});
```

base_confidence: 0.5

## Helpers

Extraia funcionalidades comuns para módulos reutilizáveis:

```javascript
// support/helpers.js
async function waitForElement(page, selector, timeout = 5000) {
  await page.waitForSelector(selector, { timeout });
}

async function takeScreenshot(page, name) {
  await page.screenshot({ path: `screenshots/${name}.png` });
}

module.exports = { waitForElement, takeScreenshot };

// Uso nos steps
const { waitForElement } = require('../support/helpers');

Then('eu devo ver o dashboard', async function () {
  await waitForElement(this.page, '.dashboard');
});
```

base_confidence: 0.5

## Organização de Diretórios

```
features/
├── authentication/
│   ├── login.feature
│   └── registration.feature
├── shopping/
│   ├── cart.feature
│   └── checkout.feature
└── admin/
    └── user-management.feature

step-definitions/
├── login-steps.js
├── cart-steps.js
└── checkout-steps.js

pages/
├── LoginPage.js
├── CartPage.js
└── CheckoutPage.js

support/
├── world.js          # CustomWorld
├── helpers.js        # Funções utilitárias
├── factories.js      # Fábricas de dados
└── hooks.js          # Before/After hooks
```

base_confidence: 0.5

## Anti-Patterns

### ❌ Steps Muito Específicos

```gherkin
# ❌ Ruim
Given que estou na página de login como usuário premium com credenciais válidas e 2FA ativado

# ✅ Bom
Given que estou na página de login
And que sou um usuário premium
And que tenho credenciais válidas
And que tenho 2FA ativado
```

### ❌ Asserções em Given/When

```gherkin
# ❌ Ruim: Given deveria ser contexto, não assertiva
Given que o dashboard está visível

# ❌ Ruim: When deveria ser ação, não assertiva
When eu clico em login e vejo o dashboard

# ✅ Bom
When eu clico em login
Then eu devo ver o dashboard
```

### ❌ Chamar Steps Dentro de Steps

```javascript
// ❌ Ruim
When('eu faço login', async function () {
  await this.Given('que estou na página de login');
  await this.When('eu insiro credenciais');
});

// ✅ Bom: extrair para helper
```

### ❌ Steps Imperativos (Foco em "Como")

```gherkin
# ❌ Ruim: focado em implementação
Scenario: Adicionar produto ao carrinho
  Given que navego para "http://shop.com/products"
  When encontro o elemento com CSS ".product[data-id='123']"
  And clico no botão com class "add-to-cart"
  And aguardo a requisição AJAX
  Then o elemento ".cart-count" deve conter "1"

# ✅ Bom: focado em negócio
Scenario: Adicionar produto ao carrinho
  Given que estou navegando por produtos
  When eu adiciono "Fone Bluetooth" ao meu carrinho
  Then meu carrinho deve conter 1 item
```

### ❌ Testar Detalhes de Implementação

```gherkin
# ❌ Ruim
Then o banco de dados deve ter 1 registro na tabela users
Then devo ver uma mensagem de erro vermelha no canto superior direito

# ✅ Bom
Then o usuário deve estar cadastrado
Then devo ver uma mensagem de erro
```

### ❌ Given Usado como Ação

```gherkin
# ❌ Ruim: Given é contexto, não ação
Given que clico no botão de submit

# ✅ Bom
When eu clico no botão de submit
```

### ❌ Cenários Dependentes

```gherkin
# ❌ Ruim: cenário depende do anterior
Scenario: Criar pedido
  When eu crio o pedido #12345

Scenario: Ver pedido
  When eu vejo o pedido #12345  # Depende do anterior!

# ✅ Bom: cada cenário prepara seu próprio contexto
Scenario: Ver pedido
  Given que existe um pedido com ID "12345"
  When eu vejo os detalhes do pedido
  Then devo ver as informações do pedido
```

base_confidence: 0.5

## Testing Pyramid

Use Cucumber adequadamente dentro da sua estratégia de testes:

```
        ╱╲
       ╱  ╲
      ╱ E2E ╲            ← Cucumber: jornadas críticas do usuário (20%)
     ╱────────╲
    ╱          ╲
   ╱ Integration ╲       ← Testes de API / serviço (30%)
  ╱────────────────╲
 ╱                  ╲
╱    Unit Tests      ╲    ← Lógica de negócio (50%)
╱──────────────────────╲
```

- **E2E (20%)**: Cucumber para jornadas críticas de usuário — alto valor, baixa quantidade
- **Integração (30%)**: Testes de API, interações entre serviços
- **Unitários (50%)**: Lógica de negócio pura, sem infraestrutura

> **Importante:** Não tente testar tudo com Cucumber. Use-o para testes de aceitação de alto valor que documentam comportamento de negócio.

---
base_confidence: 0.5

## Resumo Rápido de Boas Práticas

| Princípio                     | Descrição                                            |
| ----------------------------- | ---------------------------------------------------- |
| Cenários declarativos         | Foco no *o que*, não no *como*                       |
| Cenários independentes        | Cada cenário configura seu próprio contexto           |
| Linguagem de domínio          | Termos de negócio, não jargão técnico                |
| Um cenário, um comportamento  | Teste uma coisa por vez                              |
| Background enxuto             | Só o que é realmente comum a todos os cenários       |
| Steps componíveis             | Pequenos, reutilizáveis, combináveis                 |
| World para estado             | Nunca use variáveis globais                          |
| Helpers em vez de steps aninhados | Extraia lógica, não chame steps dentro de steps  |
| Page Objects                  | Encapsule seletores e interações de UI               |
| Factories para dados          | Evite dados hardcoded e IDs mágicos                  |
| Assertivas só em Then         | Given = contexto, When = ação, Then = verificação    |

## Ver Também

- Gherkin Syntax — A linguagem que o Cucumber executa
- Gherkin Best Practices — Boas práticas para step definitions
- Playwright BDD — Alternativa integrada ao Playwright
- BDD Spec Process — Onde Cucumber se encaixa no pipeline
- [[synthesis/playwright-bdd×cucumber|Playwright BDD × Cucumber]] — Síntese comparativa de ambas as ferramentas