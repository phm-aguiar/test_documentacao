# Chi (HTTP Router)

## Definição

**[Chi](https://github.com/go-chi/chi)** (`github.com/go-chi/chi/v5` v5.3.0) é um roteador HTTP leve, idiomático e composable para Go, 100% compatível com `net/http`. No 42 Chat, o Chi é o router principal do servidor — gerencia middleware global, grupos de rotas autenticadas, e o endpoint WebSocket.

## No Projeto

### Inicialização

Em `cmd/server/main.go`, o router é criado e configurado com middleware global:

```go
r := chi.NewRouter()

r.Use(middleware.Logger)      // Log de todas as requests
r.Use(middleware.Recoverer)   // Recovery de panics
r.Use(middleware.RealIP)      // Extrai IP real (atrás de proxy)
r.Use(middleware.RequestID)   // Gera X-Request-Id
r.Use(corsMiddleware)         // CORS para dev local
```

### Estrutura de rotas

<table>
  <thead>
    <tr>
      <th>Rota</th>
      <th>Auth</th>
      <th>Descrição</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>`GET /api/auth/42/callback`</td>
      <td>pública</td>
      <td>Callback OAuth2 — troca `?code=` por JWT</td>
    </tr>
    <tr>
      <td>`GET /metrics`</td>
      <td>pública</td>
      <td>Métricas do servidor (conexões, DB stats)</td>
    </tr>
    <tr>
      <td>`GET /api/auth/dev/login`</td>
      <td>pública (dev)</td>
      <td>Bypass OAuth2 — só com `DEV_MODE=true`</td>
    </tr>
    <tr>
      <td>`GET /ws`</td>
      <td>JWT (query)</td>
      <td>Upgrade WebSocket</td>
    </tr>
    <tr>
      <td>`GET /api/messages`</td>
      <td>JWT (header)</td>
      <td>Listar mensagens</td>
    </tr>
    <tr>
      <td>`GET /api/users/{id}/stats`</td>
      <td>JWT (header)</td>
      <td>Estatísticas do usuário</td>
    </tr>
    <tr>
      <td>`GET /api/users/{id}`</td>
      <td>JWT (header)</td>
      <td>Dados do usuário</td>
    </tr>
  </tbody>
</table>

### Middleware de autenticação

Rotas autenticadas usam `chi.Group` com `auth.JWTMiddleware`:

```go
r.Group(func(r chi.Router) {
    r.Use(auth.JWTMiddleware(jwtManager))
    r.Get("/api/messages", messagesHandler.ServeHTTP)
    r.Get("/api/users/{id}/stats", statsHandler.ServeHTTP)
    r.Get("/api/users/{id}", usersHandler.ServeHTTP)
})
```

O middleware extrai o [`JWT`](jwt.md) do header `Authorization: Bearer <token>`, valida, e injeta `UserID` e `Login` no `context.Context`. Rotas sem o grupo não são afetadas.

### Por que Chi?

<table>
  <thead>
    <tr>
      <th>Característica</th>
      <th>Benefício no 42 Chat</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>100% `net/http`</td>
      <td>Handlers padrão, sem adaptadores</td>
    </tr>
    <tr>
      <td>Middleware stacking</td>
      <td>Logger, Recoverer, RealIP, RequestID, CORS, JWT — composto limpo</td>
    </tr>
    <tr>
      <td>`chi.Group`</td>
      <td>Rotas autenticadas vs públicas com separação clara</td>
    </tr>
    <tr>
      <td>`chi.URLParam`</td>
      <td>Parâmetros de rota como `{id}` em `/api/users/{id}`</td>
    </tr>
    <tr>
      <td>Leve (~1000 LOC)</td>
      <td>Sem overhead de framework pesado</td>
    </tr>
  </tbody>
</table>

## Arquivo(s)

<table>
  <thead>
    <tr>
      <th>Arquivo</th>
      <th>Descrição</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>`cmd/server/main.go`</td>
      <td>Inicialização do router Chi com todas as rotas</td>
    </tr>
    <tr>
      <td>`internal/auth/middleware.go`</td>
      <td>Middleware JWT aplicado via chi.Group</td>
    </tr>
  </tbody>
</table>