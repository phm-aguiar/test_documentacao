---
resumo: "A integração do 42 Chat utiliza OAuth2 para autenticação inicial, que gera um JWT interno. Esse token é usado em conjunto com WebSocket para estabelecer uma conexão persistente de comunicação segura."
---

# Integração de Auth — JWT + Chi + WebSocket

Referência da arquitetura de autenticação do 42 Chat — como as três camadas (OAuth2 42, JWT interno, WebSocket) se conectam e como o token trafega do login até a conexão persistente.

base_confidence: 0.5
lifecycle: draft

## Camada 1: OAuth2 → JWT (Orquestração)

A transição da camada 1 para a 2 ocorre no callback `/api/auth/42/callback` (`cmd/server/main.go:67-94`):

```go
user, err := oauth2.ExchangeCode(code)       // Camada 1: OAuth2
token, err := jwtManager.GenerateToken(       // Camada 2: JWT
    user.ID, user.Login)
```

O JWT é gerado **imediatamente** após o upsert do usuário. O access token da 42 é descartado — daqui em diante, apenas o JWT interno importa.

### Inicialização no `main.go`

```go
oauth2     := auth.NewOAuth2(cfg, queries)       // Camada 1
jwtManager := auth.NewJWTManager(cfg.JWTSecret)   // Camada 2
wsHandler  := ws.NewHandler(hub, jwtManager, queries) // Camada 3
```

As três camadas são injetadas via constructor — sem globais, sem singletons.

base_confidence: 0.5
lifecycle: draft

## JWT Claims & Context

### Transporte das Claims

O middleware injeta as claims no `context.Context` da request usando uma chave privada:

```go
type contextKey string

const ClaimsKey contextKey = "claims"
```

Isso evita colisões com outras chaves de contexto (não é uma string exportada diretamente).

### Injeção no Contexto (`JWTMiddleware`)

```go
ctx := context.WithValue(r.Context(), ClaimsKey, claims)
next.ServeHTTP(w, r.WithContext(ctx))
```

### Extração (`GetClaims`)

```go
func GetClaims(ctx context.Context) *Claims {
    claims, ok := ctx.Value(ClaimsKey).(*Claims)
    if !ok {
        return nil
    }
    return claims
}
```

Qualquer handler downstream pode chamar `auth.GetClaims(r.Context())` para obter `UserID` e `Login` do usuário autenticado — sem re-parse do token.

base_confidence: 0.5
lifecycle: draft

## WebSocket Upgrade com Token

O endpoint `/ws` (`internal/ws/handler.go:52-90`) faz sua própria validação de token **antes** do upgrade HTTP → WebSocket.

### Estratégia de Token — Duas Fontes

```go
func (h *Handler) ServeHTTP(w http.ResponseWriter, r *http.Request) {
    // 1. Query param (prioritário)
    tokenStr := r.URL.Query().Get("token")
    if tokenStr == "" {
        // 2. Fallback: header Sec-WebSocket-Protocol
        tokenStr = r.Header.Get("Sec-WebSocket-Protocol")
    }
    // ...
}
```

| Fonte | Exemplo | Uso |
|---|---|---|
| Query param `?token=` | `ws://host/ws?token=eyJ...` | Conexão direta do browser (`new WebSocket(url)`) |
| `Sec-WebSocket-Protocol` | Header HTTP | Client que não quer expor token na URL |

> **Nota de segurança:** tokens em query params ficam em logs de servidor e histórico do browser. O header `Sec-WebSocket-Protocol` é preferível em produção, mas o query param é mantido para conveniência no desenvolvimento.

### Validação e Criação do Client

Após validar o JWT (mesmo `jwtManager.ValidateToken` usado pelo middleware REST):

```go
claims, err := h.jwtManager.ValidateToken(tokenStr)
// ... erro → 401

client := &Client{
    UserID: claims.UserID,   // Do JWT
    Login:  claims.Login,     // Do JWT
    Send:   make(chan []byte, 256),
    Hub:    h.hub,
}

h.hub.Connect(client)            // Registra no Hub, broadcast "join"
go h.writePump(client, conn)     // Goroutine de escrita (ping + broadcast)
go h.readPump(client, conn)      // Goroutine de leitura (mensagens do client)
```

### Client WebSocket

```go
type Client struct {
    UserID int
    Login  string
    Send   chan []byte    // Buffer 256 mensagens
    Hub    *Hub
}
```

O `UserID` e `Login` vêm **diretamente do JWT** — não há consulta ao banco no upgrade. Isso mantém o upgrade rápido e evita round-trip extra.

### WebSocket Upgrader

```go
var upgrader = websocket.Upgrader{
    ReadBufferSize:  1024,
    WriteBufferSize: 1024,
    CheckOrigin: func(r *http.Request) bool {
        return true  // MVP: aceita qualquer origem
    },
}
```

**Atenção:** `CheckOrigin` retornando `true` é seguro apenas para dev local. Em produção, valide a origem contra uma whitelist.

### Constantes de Tempo

| Constante | Valor | Propósito |
|---|---|---|
| `writeWait` | 10s | Timeout para escrever uma mensagem |
| `pongWait` | 60s | Tempo máximo aguardando pong do client |
| `pingPeriod` | 30s | Intervalo de envio de ping (deve ser < pongWait) |
| `maxMessageSize` | 6144 | 6KB máximo por mensagem lida |

### Ciclo de Vida da Conexão

```
Upgrade → Connect(Hub) → readPump (loop) + writePump (loop)
                              │                    │
                         mensagens dos       ping a cada 30s
                         clients → broadcast  broadcast para client
                              │                    │
                         Disconnect(Hub) ←── conexão cai/erra
                         broadcast "leave"
```

base_confidence: 0.5
lifecycle: draft

## Rotas e Auth — Tabela Resumo

| Rota | Auth | Método |
|---|---|---|
| `/api/auth/42/callback` | Nenhuma (troca code por JWT) | GET |
| `/api/auth/dev/login` | Nenhuma (só existe com `DEV_MODE=true`) | GET |
| `/metrics` | Nenhuma | GET |
| `/api/messages` | `JWTMiddleware` → `Authorization: Bearer <jwt>` | GET |
| `/api/users/{id}` | `JWTMiddleware` → `Authorization: Bearer <jwt>` | GET |
| `/api/users/{id}/stats` | `JWTMiddleware` → `Authorization: Bearer <jwt>` | GET |
| `/ws` | Validação interna: `?token=<jwt>` ou `Sec-WebSocket-Protocol` | GET (Upgrade) |

base_confidence: 0.5
lifecycle: draft

## Dependências

```go
// go.mod
github.com/go-chi/chi/v5 v5.3.0       // Router + middleware chain
github.com/golang-jwt/jwt/v5 v5.3.1    // JWT criação/validação
github.com/gorilla/websocket v1.5.3     // WebSocket upgrade + pumps
```

Nenhuma dependência externa de OAuth2 — implementação manual com `net/http`.