---
resumo: "O TDD Anti-Patterns aborda problemas como testes sem asserções reais e configuração excessiva, sugerindo práticas melhores para garantir que os testes sejam confiáveis e eficientes."
---

# TDD Anti-Patterns — Catálogo de Referência

### 1. The Liar (O Mentiroso) — Testes sem Asserções Reais

**Problema:** O teste passa mas não verifica o comportamento que afirma testar.

**Evite isso:**
```python
def test_user_is_saved():
    user = User(email="test@example.com")
    repository.save(user)
    # Sem asserção! Sempre passa
```

**Faça isso:**
```python
def test_user_is_saved():
    user = User(email="test@example.com")
    repository.save(user)
    saved_user = repository.get_by_email("test@example.com")
    assert saved_user is not None
    assert saved_user.email == "test@example.com"
```

**Pontos-chave:**
- Sempre inclua asserções que verifiquem o comportamento esperado
- Teste o resultado observável, não apenas se o código executa sem erros
- Se não há asserção, o teste está mentindo sobre o que verifica

### 3. Excessive Setup — Configuração Excessiva

**Problema:** Testes exigem configuração massiva (50+ linhas) antes de chegar ao teste real. Isso é sinal de código com acoplamento forte e muitas dependências.

**O que sinaliza:**
- Seu código tem dependências demais
- Classes estão fazendo demais (violando SRP — Single Responsibility Principle)
- Baixa separação de concerns
- Acoplamento forte entre componentes

**Exemplo do problema:**
```python
def test_process_order():
    # 50+ linhas de setup...
    db = Database("connection_string")
    email_service = EmailService(api_key="...")
    payment_gateway = PaymentGateway(merchant_id="...")
    inventory_service = InventoryService(db)
    shipping_service = ShippingService(api_key="...")
    tax_calculator = TaxCalculator(region="US", db=db)
    discount_engine = DiscountEngine(db, email_service)
    order_processor = OrderProcessor(
        db, email_service, payment_gateway,
        inventory_service, shipping_service,
        tax_calculator, discount_engine
    )
    # Finalmente, o teste...
    result = order_processor.process(order_data)
    assert result.success
```

**Solução — Simplifique o design:**
```python
@pytest.fixture
def order_processor():
    # Dependências simplificadas com implementações em memória
    return OrderProcessor(
        repository=InMemoryOrderRepository(),
        emailer=MockEmailer()
    )

def test_process_order(order_processor):
    # ARRANGE: Setup mínimo e focado
    order = Order(items=[...])

    # ACT
    result = order_processor.process(order)

    # ASSERT
    assert result.success
```

**Princípios-chave:**
- Se os testes são difíceis de configurar, o código é difícil de usar
- Use injeção de dependência para reduzir acoplamento
- Crie test doubles em memória em vez de infraestrutura completa
- Extraia setup complexo em fixtures bem nomeadas
- Considere se sua classe está fazendo demais

### 5. Fragile Tests (Testes Frágeis) — Testes que Quebram Sem Motivo

**Problema:** Testes que quebram quando código não relacionado muda, ou quando a estrutura interna muda apesar do comportamento externo permanecer o mesmo.

**Causas comuns:**

**a) Acoplamento a detalhes de implementação:**
```python
def test_cache_uses_dictionary():
    cache = Cache()
    cache.set("key", "value")
    # RUIM: Testa implementação interna
    assert isinstance(cache._data, dict)
    assert "key" in cache._data
```

**b) Dependência de ordem de execução:**
```python
# RUIM: Teste que depende de outro teste rodar antes
all_users = []
def test_create_user():
    all_users.append("user1")
    assert len(all_users) == 1

def test_create_another_user():
    all_users.append("user2")
    assert len(all_users) == 2  # Falha se rodar sozinho!
```

**c) Asserções muito específicas:**
```python
def test_format_currency():
    result = format_currency(10.5)
    assert result == "R$ 10,50"  # Frágil: muda com locale
```

**Soluções:**
- Teste comportamento, não implementação
- Garanta isolamento total entre testes
- Use asserções flexíveis quando apropriado
- Não acesse atributos privados (`_`)

```python
# BOM: Testa comportamento observável
def test_cache_retrieves_stored_values():
    cache = Cache()
    cache.set("key", "value")
    assert cache.get("key") == "value"

def test_cache_returns_none_for_missing_keys():
    cache = Cache()
    assert cache.get("missing") is None
```

**O princípio:** Teste o "o quê", não o "como". Teste comportamento, não implementação.

### 7. Interdependent Tests (Testes Interdependentes) — Testes que Dependem Uns dos Outros

**Problema:** Testes que compartilham estado, dependem de ordem de execução, ou assumem que outros testes rodaram antes.

**Evite isso:**
```python
# RUIM: Testes que dependem de estado compartilhado
users_db = {}

def test_create_user():
    users_db["user1"] = {"name": "Alice"}
    assert len(users_db) == 1  # Funciona se for o primeiro

def test_create_user_fails_if_duplicate():
    # Falha se test_create_user não rodou antes!
    assert "user1" in users_db
    # ...
```

**Faça isso:**
```python
# BOM: Cada teste cria seu próprio cenário
def test_create_user():
    db = InMemoryDatabase()
    service = UserService(db)
    user = service.create("Alice")
    assert user.name == "Alice"
    assert db.count() == 1

def test_create_user_fails_if_duplicate():
    db = InMemoryDatabase()
    db.save(User(name="Alice"))  # Setup explícito
    service = UserService(db)
    with pytest.raises(DuplicateUserError):
        service.create("Alice")
```

**Sinais de alerta:**
- Variáveis globais ou de módulo sendo modificadas em testes
- Testes que só passam quando executados em uma ordem específica
- Uso de `@pytest.mark.dependency` ou similar
- Testes que falham quando executados isoladamente (`pytest test_file.py::test_func`)
- Estado vazando entre testes via singletons, caches globais

**Solução:**
- Cada teste deve ser executável isoladamente
- Use fixtures com escopo `function` (padrão)
- Reset todo estado compartilhado entre testes
- Nunca dependa de side effects de outros testes
- Use `autouse=True` em fixtures para reset automático

```python
@pytest.fixture(autouse=True)
def reset_database():
    """Reseta o banco antes de cada teste."""
    Database.reset()
    yield
```

## Ver Também

- TDD Methodology — Visão geral e ciclo Red-Green-Refactor
- TDD FIRST Principles — Princípios e padrão AAA
- BDD Spec Process — BDD complementa TDD