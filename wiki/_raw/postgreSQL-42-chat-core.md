---
resumo: "O PostgreSQL é utilizado no projeto 42 Chat Core para gerenciar banco de dados, incluindo migrations e schemas. As migrations são executadas automaticamente ao iniciar o contêiner Docker."
---

# PostgreSQL no 42 Chat Core

Referência prática de como o PostgreSQL é usado no projeto **42 Chat Core** — do pool de conexões ao schema, passando por migrations e patterns de queries.

base_confidence: 0.5
lifecycle: draft

## Migrations

As migrations vivem em `internal/db/migrations/` e são montadas como volume no PostgreSQL via `docker-compose.yml`:

```yaml
volumes:
  - ./internal/db/migrations:/docker-entrypoint-initdb.d:ro,z
```

O entrypoint oficial do PostgreSQL (`postgres:16-alpine`) executa arquivos `.sql` desse diretório em ordem alfabética na primeira inicialização.

### Schema: 001_init.sql

#### Tabela `users`

```sql
CREATE TABLE IF NOT EXISTS users (
    id          SERIAL          PRIMARY KEY,
    login       VARCHAR(50)     NOT NULL UNIQUE,
    image_url   TEXT,
    current_host VARCHAR(20),
    level       NUMERIC(4,2)    NOT NULL DEFAULT 0,
    created_at  TIMESTAMPTZ     NOT NULL DEFAULT NOW()
);
```

- `id` é **SERIAL** (auto-increment), mas o valor real vem do ID da API 42 — o `UpsertUser` insere com o ID fornecido.
- `login` tem `UNIQUE` — usado como chave alternativa de lookup (`SelectUserByLogin`).
- `level` é `NUMERIC(4,2)` — precisão de centésimos (ex: 12.34).

#### Tabela `messages`

```sql
CREATE TABLE IF NOT EXISTS messages (
    id          UUID            PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id     INT             NOT NULL,
    content     TEXT            NOT NULL,
    created_at  TIMESTAMPTZ     NOT NULL DEFAULT NOW(),
    deleted_at  TIMESTAMPTZ,

    CONSTRAINT fk_messages_user
        FOREIGN KEY (user_id) REFERENCES users (id)
        ON DELETE CASCADE,

    CONSTRAINT chk_content_length
        CHECK (char_length(content) <= 5000)
);
```

- `id` é **UUID v4** gerado pelo PostgreSQL (`gen_random_uuid()`) — não pelo Go.
- `user_id` tem `ON DELETE CASCADE` — se um usuário for deletado, suas mensagens somem também.
- `content` tem `CHECK (char_length(content) <= 5000)` — validação no banco, não só no código.
- `deleted_at` é `TIMESTAMPTZ` nullable — permite **soft delete**: a mensagem permanece no banco, mas não é retornada nas queries normais.

#### Índices

| Índice                        | Tipo          | Finalidade                                    |
|-------------------------------|---------------|-----------------------------------------------|
| `idx_messages_created_at_desc`| B-tree DESC   | Listagem cronológica reversa (mais novas primeiro) |
| `idx_messages_user_id`        | B-tree        | Lookup rápido por `user_id`                   |
| `idx_messages_active`         | **Partial**   | Indexa só linhas com `deleted_at IS NULL`     |

O `idx_messages_active` é um **índice parcial** — cobre apenas mensagens não-deletadas. Isso reduz o tamanho do índice e acelera a query principal de listagem (`SelectRecentMessages`), que sempre filtra por `WHERE m.deleted_at IS NULL`.

base_confidence: 0.5
lifecycle: draft

## Schema Design — Decisões

| Decisão                      | Justificativa                                           |
|------------------------------|---------------------------------------------------------|
| UUID gerado no PostgreSQL    | Evita round-trip Go→DB para gerar ID; `gen_random_uuid()` é nativo e performático |
| Soft delete (`deleted_at`)   | Auditoria, undo, e conformidade (nunca se perde dado)   |
| Partial index                | Otimiza a query mais quente do sistema (listar mensagens ativas) |
| `ON DELETE CASCADE`          | Consistência automática users↔messages                  |
| `CHECK` constraint no banco  | Defesa em profundidade — validação dupla Go + PostgreSQL |
| `NUMERIC(4,2)` para level    | Precisão decimal exata, sem surpresas de float          |
| `SERIAL` para `users.id`     | Fallback de auto-increment; valor real sobrescrito pelo upsert |
| `TIMESTAMPTZ` (com timezone) | Consistência entre servidores em fusos diferentes       |

base_confidence: 0.5
lifecycle: draft

## Pitfalls

### 1. `sql.Open` não conecta
`sql.Open("postgres", url)` apenas valida o driver e a URL — **não abre conexão**. Sempre chame `db.Ping()` depois.

### 2. Pool tuning para hardware específico
`SetMaxOpenConns(25)` é calibrado para **t2.micro (1 GB RAM)**. Em hardware maior, aumente. Em hardware menor, reduza. Conexões PostgreSQL ocupam ~2-10 MB cada no servidor.

### 3. Transações implícitas em migrations
`001_init.sql` usa `BEGIN; … COMMIT;` — todas as operações são atômicas. Se qualquer statement falhar, o schema inteiro é rollback. **Nunca** remova o wrapper de transação.

### 4. Não usar `ON CONFLICT DO NOTHING`
`UpsertUser` usa `DO UPDATE` — sempre queremos os dados mais recentes do OAuth2. `DO NOTHING` ignoraria updates de avatar/login/level.

### 5. Timezone em `TIMESTAMPTZ`
Sempre use `TIMESTAMPTZ` (com timezone), não `TIMESTAMP`. O PostgreSQL armazena sempre em UTC internamente e converte na leitura. Sem timezone, comparações entre servidores em fusos diferentes quebram.

### 6. Migrations executadas só na primeira inicialização
O diretório `docker-entrypoint-initdb.d` só executa scripts quando o volume de dados (`pgdata`) está **vazio**. Para adicionar migrations depois, crie um novo arquivo (ex: `002_xxx.sql`) e recrie o volume (`docker compose down -v`).

### 7. Conexões idle vs memory
`SetConnMaxIdleTime(5 * time.Minute)` é importante em t2.micro: conexões ociosas consomem RAM no servidor PostgreSQL. Sem esse parâmetro, conexões idle podem acumular até `SetMaxIdleConns` e nunca serem liberadas.