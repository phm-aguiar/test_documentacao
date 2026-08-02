---
resumo: "O texto descreve a configuração de infraestrutura utilizando Docker e Docker Compose para o projeto 42 Chat Core, incluindo um serviço PostgreSQL e um volume persistente. O docker-compose.yml define dois serviços (postgres e server), uma rede isolada e um volume para armazenamento do banco de dados."
---

# Docker & Compose no 42 Chat Core

Referência da infraestrutura Docker do projeto — do `Dockerfile` multistage ao `docker-compose.yml` com PostgreSQL integrado.

base_confidence: 0.5
lifecycle: draft

## docker-compose.yml — Estrutura

O compose define **2 serviços** + 1 volume + 1 rede.

```
services:
  postgres   → PostgreSQL 16 Alpine
  server     → 42 Chat Core (build local)

volumes:
  pgdata     → Persistência do banco

networks:
  42chat     → Bridge network isolada
```

### Serviço: postgres

```yaml
postgres:
  image: postgres:16-alpine
  container_name: 42chat-postgres
  restart: unless-stopped
  ports:
    - "${POSTGRES_PORT:-5432}:5432"
  environment:
    POSTGRES_USER: ${POSTGRES_USER:-chat}
    POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:-banana42}
    POSTGRES_DB: ${POSTGRES_DB:-chat}
  volumes:
    - pgdata:/var/lib/postgresql/data
    - ./internal/db/migrations:/docker-entrypoint-initdb.d:ro,z
  healthcheck:
    test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER:-chat} -d ${POSTGRES_DB:-chat}"]
    interval: 5s
    timeout: 3s
    retries: 5
  networks:
    - 42chat
```

| Configuração             | Detalhe                                              |
|--------------------------|------------------------------------------------------|
| `postgres:16-alpine`     | Versão fixa (16) + Alpine (menor footprint)          |
| `unless-stopped`         | Reinicia automaticamente, exceto se parado manualmente |
| `${VAR:-default}`        | Fallback com valor padrão se a env var não existir   |
| `pgdata` volume          | Persiste dados entre recriações do container         |
| `migrations:ro,z`        | Read-only + SELinux label (`z` = shared, `Z` = private) |
| `docker-entrypoint-initdb.d` | Executa `.sql` na primeira inicialização         |

### Serviço: server

```yaml
server:
  build:
    context: .
    dockerfile: Dockerfile
  container_name: 42chat-server
  restart: unless-stopped
  ports:
    - "${PORT:-8080}:${PORT:-8080}"
  depends_on:
    postgres:
      condition: service_healthy
  environment:
    PORT: ${PORT:-8080}
    DATABASE_URL: postgres://${POSTGRES_USER}:${POSTGRES_PASSWORD}@postgres:5432/${POSTGRES_DB}?sslmode=disable
    JWT_SECRET: ${JWT_SECRET:-change-me-in-production-please}
    DEV_MODE: ${DEV_MODE:-false}
    DEV_USER: ${DEV_USER:-marvin}
    FORTYTWO_CLIENT_ID: ${FORTYTWO_CLIENT_ID:-}
    FORTYTWO_CLIENT_SECRET: ${FORTYTWO_CLIENT_SECRET:-}
    FORTYTWO_REDIRECT_URI: ${FORTYTWO_REDIRECT_URI:-http://localhost:5173}
    FORTYTWO_API_URL: ${FORTYTWO_API_URL:-https://api.intra.42.fr}
  networks:
    - 42chat
```

| Configuração                      | Detalhe                                          |
|-----------------------------------|--------------------------------------------------|
| `depends_on.condition: service_healthy` | Só sobe quando o PostgreSQL passar no healthcheck |
| `DATABASE_URL`                    | Usa hostname `postgres` (nome do serviço no compose) |
| `sslmode=disable`                 | Conexão interna na bridge network — sem TLS       |
| `${VAR:-default}`                 | Todas as env vars têm fallback seguro             |

base_confidence: 0.5
lifecycle: draft

## Health Checks

### PostgreSQL

```yaml
healthcheck:
  test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER:-chat} -d ${POSTGRES_DB:-chat}"]
  interval: 5s
  timeout: 3s
  retries: 5
```

- `pg_isready` é a ferramenta oficial de health check do PostgreSQL.
- **5 retries × 5s interval = 25s máximo** de espera inicial.
- O server usa `depends_on: condition: service_healthy` — **não sobe antes do banco estar pronto**.

### Server

O server **não tem healthcheck explícito no compose**, mas o `NewPostgres()` faz `db.Ping()` no startup — se o banco não responder, o container crasha e o `restart: unless-stopped` tenta de novo.

base_confidence: 0.5
lifecycle: draft

## Rede e Volumes

### Network

```yaml
networks:
  42chat:
    driver: bridge
```

- **Bridge network** isolada — containers se comunicam por hostname (`postgres`, `server`).
- Sem exposição externa do PostgreSQL (a porta `5432` mapeada é opcional, só para debug local).

### Volume

```yaml
volumes:
  pgdata:
    driver: local
```

- **`driver: local`** — volume gerenciado pelo Docker, persiste em `/var/lib/docker/volumes/`.
- Sobrevive a `docker compose down` (sem `-v`).
- Para resetar completamente: `docker compose down -v`.

### Mount bind de migrations

```yaml
- ./internal/db/migrations:/docker-entrypoint-initdb.d:ro,z
```

- **`:ro`** — read-only (container não modifica migrations).
- **`:z`** — SELinux label compartilhado (necessário em Fedora/RHEL/CentOS com SELinux enforcing).

---
base_confidence: 0.5
lifecycle: draft

## Comandos do dia a dia

```bash
# Subir tudo (primeira vez ou após mudanças)
docker compose up --build -d

# Ver logs
docker compose logs -f server

# Ver status dos serviços
docker compose ps

# Parar sem perder dados
docker compose down

# Parar e resetar banco (recria migrations)
docker compose down -v
docker compose up --build -d

# Acessar psql
docker compose exec postgres psql -U chat -d chat

# Rebuild só do server (após mudar código Go)
docker compose up --build -d server
```