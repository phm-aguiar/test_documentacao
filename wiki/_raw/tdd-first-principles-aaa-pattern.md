---
resumo: "O TDD FIRST é um conjunto de princípios (F - Rápido, I - Independente, S - Repetível, T - Independente dos Ambientes) que guiam a escrita de testes unitários eficazes em desenvolvimento ágil. O AAA Pattern (Arrange - Configurar, Act - Executar, Assert - Verificar) é uma estrutura recomendada para organizar os testes, garantindo que eles sejam claros e fáceis de entender e manter."
---

# TDD FIRST Principles & AAA Pattern

## Princípios FIRST

Escreva testes que sigam os princípios FIRST para um conjunto de testes robusto.

### F — Fast (Rápido)

**Testes devem rodar rapidamente (milissegundos, não segundos).**

**Por quê:**
- Testes lentos desencorajam execução frequente
- O ciclo de feedback rápido é essencial para TDD
- A produtividade do desenvolvedor depende de ciclos de teste rápidos

**Como:**
- Evite operações de I/O (disco, rede, banco de dados) em testes unitários
- Use implementações em memória
- Mock dependências externas
- Mantenha a configuração do teste mínima

**Exemplo:**

**Lento:**
```python
def test_user_registration():
    # Lento: Cria conexão real com banco de dados
    db = PostgreSQLDatabase("postgresql://localhost/test")
    db.execute("CREATE TABLE users ...")
    repository = UserRepository(db)
    # ...
    db.execute("DROP TABLE users")
```

**Rápido:**
```python
def test_user_registration():
    # Rápido: Repositório em memória
    repository = InMemoryUserRepository()
    result = register_user({"email": "test@example.com"}, repository)
    assert result.success
```

### R — Repeatable (Repetível)

**Mesmos resultados toda vez, independente de ambiente ou ordem.**

**Por quê:**
- Cria confiança nos testes
- Sem testes flaky (instáveis)
- Funciona em qualquer máquina
- Comportamento determinístico

**Como:**
- Evite depender de hora do sistema ou valores aleatórios
- Não dependa de serviços externos
- Use mocks para comportamento não-determinístico
- Controle todas as entradas

**Exemplo:**

**Não Repetível:**
```python
def test_user_age():
    # RUIM: Resultado muda com o tempo
    user = User(birth_year=2000)
    assert user.age == 24  # Falha em 2026!
```

**Repetível:**
```python
def test_user_age():
    # BOM: Entrada explícita e controlada
    user = User(birth_year=2000)
    age = user.calculate_age(current_year=2024)
    assert age == 24  # Sempre verdadeiro
```

### T — Timely (Oportuno)

**Escritos antes (ou no máximo junto com) o código de produção.**

**Por quê:**
- Garante que os testes podem falhar (não são perenes)
- Direciona um design de API melhor
- Previne viés de implementação
- Força a pensar nos requisitos primeiro

**Como:**
- Escreva o teste primeiro (RED)
- Depois escreva o código mínimo para passar (GREEN)
- Finalmente refatore (REFACTOR)
- Nunca escreva código sem um teste falhando primeiro

**Exemplo:**

**Oportuno (jeito TDD):**
```
1. Escreva teste para funcionalidade X (RED)
2. Implemente funcionalidade X (GREEN)
3. Refatore (REFACTOR)
4. Commit
```

**Não Oportuno (jeito tradicional):**
```
1. Implemente funcionalidade X
2. Escreva teste para funcionalidade X (sempre passa — perene!)
```

## Ver Também

- TDD Methodology — Ciclo Red-Green-Refactor
- TDD Anti-Patterns — Catálogo de anti-patterns
- QA Overview — Onde TDD se encaixa na estratégia SDD