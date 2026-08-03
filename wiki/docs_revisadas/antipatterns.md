resumo: "Gherkin Anti-Patterns é um guia para escrever cenários de teste em Gherkin de forma clara e eficaz, evitando padrões ruins como cenários longos, passos imperativos ou dados irrelevantes. O foco é garantir que os testes avaliem o comportamento esperado do sistema em vez da implementação."

# Gherkin Anti-Patterns

## 1. Scenario with multiple When/Then
- **Bad:** a scenario with "When I do A, Then I see X, When I do B, Then I see Y"
- **Good:** two separate scenarios, each with its own When/Then

## 2. Imperative Steps (UI-specific)
- **Bad:** "Given that I click on the 'File' menu and select 'Save'"
- **Good:** "Given that I save the document"

## 3. Irrelevant data in the scenario
- **Bad:** "Given that user 'joao' born on '01/01/1990' with CPF '123.456.789-00' logs in..."
- **Good:** "Given that a valid user logs in" (specific data goes into the steps, not the scenario)

## 4. Scenario without clear assertion
- **Bad:** "When I log in, Then the system responds" (responds what?)
- **Good:** "When I log in, Then the status code is 200 AND the body contains 'token'"

## 5. Testing implementation, not behavior
- **Bad:** "Then the saveUser() function is called 1 time"
- **Good:** "Then the user appears in the user list"

## 6. Very long scenario (more than 5-7 steps)
Break into smaller scenarios. Long scenario = hard to understand what failed.

## 7. Conflicting data between scenarios
If two scenarios assume different states of the system, use separate Backgrounds or feature files.