---
resumo: "O Test-Driven Development (TDD) é uma metodologia de desenvolvimento onde os testes são escritos antes do código, garantindo que ele funcione corretamente desde o início. O ciclo de desenvolvimento TDD segue o padrão 'Red-Green-Refactor' e inclui princípios como FIRST (Fail Fast, Isolation, Repeat), AAA (Arrange-Act-Assert) e naming conventions específicas para testes."
---

# Metodologia TDD — Test-Driven Development


# Metodologia TDD — Test-Driven Development

## Índice

1. [O Ciclo Red-Green-Refactor-Commit](#o-ciclo-red-green-refactor-commit)
2. [Princípios FIRST](#princípios-first)
3. [Padrão AAA (Arrange-Act-Assert)](#padrão-aaa-arrange-act-assert)
4. [Naming Conventions para Testes](#naming-conventions-para-testes)
5. [Organização de Testes](#organização-de-testes)
6. [Quando Testar o Quê](#quando-testar-o-quê)
7. [8 Anti-Patterns de TDD](#8-anti-patterns-de-tdd)

base_confidence: 0.5

### 2. GREEN — Faça o Teste Passar

**Objetivo:** Fazer funcionar, sem se preocupar com perfeição ainda.

**O que fazer:**
- Escreva o código **mínimo necessário** para fazer o teste passar
- Não adicione funcionalidades não cobertas pelo teste
- Simplicidade e velocidade acima de elegância nesta etapa
- Quando o teste fica verde, você tem uma rede de segurança para refatorar

**Por que é importante:**
- Valida que o teste pode passar
- Fornece código funcional o mais rápido possível
- Cria uma rede de segurança antes da otimização
- Mantém o foco em resolver um problema de cada vez

**Exemplo:**

```python
def sortArray(arr):
    # GREEN: Implementação simples faz o teste passar
    return sorted(arr)  # Usa o sort nativo do Python
```

**Saída do teste:**
```
test_sort_array_ascending PASSED
```

**Mindset da "coisa mais simples":**

Às vezes a implementação mais simples é quase trivial:

```python
# Primeiro teste
def test_get_greeting_returns_hello():
    assert get_greeting() == "Hello"

# Implementação mais simples (sim, é sério!)
def get_greeting():
    return "Hello"
```

Parece bobo, mas é TDD válido! Adicione mais testes para forçar a solução geral:

```python
# Segundo teste força a generalização
def test_get_greeting_with_name_returns_personalized_greeting():
    assert get_greeting("Alice") == "Hello, Alice"

# Agora precisamos de uma implementação real
def get_greeting(name=None):
    if name:
        return f"Hello, {name}"
    return "Hello"
```

**Perguntas-chave:**
- Qual o código mais simples que faz este teste passar?
- Estou adicionando funcionalidades não cobertas pelos testes?
- O teste realmente passa agora?
- Estou pronto para refatorar?

base_confidence: 0.5

### 4. COMMIT — Salve Seu Progresso

**Objetivo:** Criar commits granulares e significativos.

**O que fazer:**
- Commit após completar cada ciclo RED-GREEN-REFACTOR
- Cada commit representa um estado funcional com testes passando
- Opcional: faça commit antes da refatoração como rede de segurança extra
- Use mensagens de commit descritivas que expliquem o comportamento adicionado
- Commits menores e frequentes são melhores que grandes e infrequentes

**Por que é importante:**

**Benefícios de commits frequentes:**
- Reduz o volume médio de trabalho perdido durante reverts
- Cria um histórico alinhado com os casos de teste
- Facilita a revisão de código
- Fornece checkpoints naturais para experimentação
- Conta a história de como a funcionalidade foi construída

**Exemplos de mensagens de commit:**

```bash
# Após RED-GREEN
git commit -m "feat: Add sortArray function with basic implementation"

# Após REFACTOR
git commit -m "refactor: Replace bubble sort with merge sort for better performance"

# Outro ciclo RED-GREEN
git commit -m "feat: Add support for custom sort comparator"
```

**Estratégias de frequência de commit:**

**Estratégia 1: Commit após cada ciclo**
```
RED → GREEN → COMMIT → REFACTOR → COMMIT
```

**Estratégia 2: Commit apenas após refatoração**
```
RED → GREEN → REFACTOR → COMMIT
```

Ambas são válidas. Escolha a que funciona para seu time.

**Perguntas-chave:**
- Todos os testes estão passando?
- Este é um checkpoint lógico?
- Minha mensagem de commit explica claramente o que mudou?
- O commit é pequeno o suficiente para ser revisado facilmente?

base_confidence: 0.5


## Organização de Testes

### Estrutura de Diretórios Recomendada

```
projeto/
├── src/
│   └── pacote/
│       ├── models/
│       ├── use_cases/
│       ├── controllers/
│       └── repositories/
└── tests/
    ├── unit/                 # Testes rápidos e isolados
    │   ├── test_models.py
    │   ├── test_use_cases.py
    │   └── test_repositories.py
    ├── integration/          # Testes com dependências reais
    │   ├── test_api_endpoints.py
    │   └── test_database.py
    ├── conftest.py           # Fixtures compartilhadas
    └── __init__.py
```

### Testes Unitários vs Testes de Integração

| Aspecto | Testes Unitários | Testes de Integração |
|---------|------------------|----------------------|
| **Escopo** | Unidade isolada (função/classe) | Múltiplos componentes juntos |
| **Velocidade** | Milissegundos | Segundos |
| **I/O** | Nenhum (mocks/repositórios em memória) | Banco real, rede, etc. |
| **Dependências** | Mocks/Stubs/Fakes | Dependências reais |
| **Frequência** | Durante desenvolvimento constante | Antes de commits/push |
| **Exemplo** | Testar validação de email | Testar fluxo completo de registro |

```python
# Teste unitário — rápido, sem I/O
def test_user_password_verification():
    user = User(email="test@example.com", password="secret")
    assert user.verify_password("secret") is True
    assert user.verify_password("wrong") is False

# Teste de integração — usa banco real
def test_save_and_retrieve_user(database_connection):
    repository = UserRepository(database_connection)
    user = User(email="test@example.com")
    repository.save(user)
    retrieved = repository.get_by_email("test@example.com")
    assert retrieved.email == user.email
```

### Fixtures Compartilhadas (conftest.py)

Use `conftest.py` para compartilhar fixtures entre múltiplos arquivos de teste:

```python
# tests/conftest.py
import pytest

@pytest.fixture
def user_repository():
    """Fixture compartilhada disponível para todos os testes."""
    return InMemoryUserRepository()

@pytest.fixture(scope="module")
def database_connection():
    """Conexão de banco com escopo de módulo."""
    conn = create_test_database()
    yield conn
    conn.close()
```

Testes em qualquer arquivo podem usar estas fixtures:

```python
# tests/unit/test_user_service.py
def test_register_user(user_repository):
    service = UserService(user_repository)
    result = service.register("test@example.com", "password")
    assert result.success
```

### Escopos de Fixture no pytest

| Escopo | Ciclo de Vida | Uso Típico |
|--------|---------------|------------|
| `function` (padrão) | Criada para cada função de teste | Objetos simples, sem estado |
| `class` | Uma vez por classe de teste | Setup compartilhado na classe |
| `module` | Uma vez por módulo `.py` | Conexões de banco (read-only) |
| `session` | Uma vez por sessão de teste | Configuração de ambiente |

base_confidence: 0.5


## Resumo

**O Ciclo TDD:**
1. **RED** — Escreva um teste que falha primeiro
2. **GREEN** — Faça passar com código mínimo
3. **REFACTOR** — Melhore o design
4. **COMMIT** — Salve o progresso

**Os 8 Anti-Patterns:**

| # | Anti-Pattern | Sintoma | Solução |
|---|--------------|---------|---------|
| 1 | The Liar | Teste sem asserção real | Sempre verifique o resultado |
| 2 | Evergreen Tests | Teste que nunca falhou | Escreva o teste antes do código |
| 3 | Excessive Setup | 50+ linhas de setup | Simplifique o design, use fixtures |
| 4 | Assertion-Free Tests | Nenhum `assert` no teste | Todo teste precisa verificar algo |
| 5 | Fragile Tests | Quebra sem mudança de comportamento | Teste comportamento, não implementação |
| 6 | Slow Tests | Leva segundos para rodar | Separe lógica de I/O |
| 7 | Interdependent Tests | Falha quando roda sozinho | Cada teste é independente |
| 8 | Testing Implementation | Acessa atributos privados | Teste pela interface pública |

**Lembre-se:**
- Testes difíceis de escrever → código difícil de usar
- Refatoração é obrigatória, não opcional
- Testes são documentação executável
- Comece simples, adicione complexidade incrementalmente
- Commit frequente, histórico claro


## Princípios FIRST e Padrão AAA

> **Movido para:** TDD FIRST Principles & AAA Pattern — Consulte a página dedicada para o detalhamento completo dos princípios FIRST (Fast, Isolated, Repeatable, Self-Validating, Timely) e do padrão Arrange-Act-Assert com exemplos em Python/pytest.

## Anti-Patterns de TDD

> **Movido para:** TDD Anti-Patterns — Consulte o catálogo completo dos 8 anti-patterns: The Liar, Excessive Setup, The Giant, The Mockery, The Inspector, The Slow Poke, The Generous Leftovers, e The Free Ride. Cada entrada inclui problema, exemplo ruim, diagnóstico e solução com código Python/pytest.

## Ver Também

- TDD FIRST Principles & AAA Pattern — Princípios e organização de testes
- TDD Anti-Patterns — Catálogo de anti-patterns
- BDD Spec Process — BDD complementa TDD
- QA Overview — Estratégia de QA no framework SDD
- Recipe Step Executor — Executor de workflows com TDD