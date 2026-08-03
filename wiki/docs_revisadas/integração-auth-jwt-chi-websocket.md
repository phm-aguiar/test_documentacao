# Authentication Integration — JWT + Chi + WebSocket

Reference for the 42 Chat authentication architecture — how the three layers (OAuth2 42, internal JWT, WebSocket) connect and how the token travels from login to persistent connection.

## Layer 1: OAuth2 → JWT (Orchestration)

The transition from layer 1 to 2 occurs in the `/api/auth/42/callback` endpoint (`cmd/server/main.go:67-94`):

```go
user, err := oauth2.ExchangeCode(code)       // Layer 1: OAuth2
token, err := jwtManager.GenerateToken(       // Layer 2: JWT
    user.ID, user.Login)
```

The JWT is generated **immediately** after the user upsert. The access token from 42 is discarded — from now on, only the internal JWT matters.

### Initialization in `main.go`

```go
oauth2     := auth.NewOAuth2(cfg, queries)       // Layer 1
jwtManager := auth.NewJWTManager(cfg.JWTSecret)   // Layer 2
wsHandler  := ws.NewHandler(hub, jwtManager, queries) // Layer 3
```

The three layers are injected via constructor — no globals, no singletons.


## JWT Claims & Context

### Transporting the Claims

The middleware injects the claims into the `context.Context` of the request using a private key:

```go
type contextKey string

const ClaimsKey contextKey = "claims"
```

This avoids collisions with other context keys (it is not an exported string directly).

### Injection in Context (`JWTMiddleware`)

```go
ctx := context.WithValue(r.Context(), ClaimsKey, claims)
next.ServeHTTP(w, r.WithContext(ctx))
```

### Extraction (`GetClaims`)

```go
func GetClaims(ctx context.Context) *Claims {
    claims, ok := ctx.Value(ClaimsKey).(*Claims)
    if !ok {
        return nil
    }
    return claims
}
```

Any downstream handler can call `auth.GetClaims(r.Context())` to get the user's `UserID` and `Login` from the authenticated user — without re-parsing the token.


## WebSocket Upgrade with Token

The `/ws` endpoint (`internal/ws/handler.go:52-90`) performs its own token validation **before** the HTTP → WebSocket upgrade.

### Token Strategy — Two Sources

```go
func (h *Handler) ServeHTTP(w http.ResponseWriter, r *http.Request) {
    // 1. Query param (priority)
    tokenStr := r.URL.Query().Get("token")
    if tokenStr == "" {
        // 2. Fallback: header Sec-WebSocket-Protocol
        tokenStr = r.Header.Get("Sec-WebSocket-Protocol")
    }
    // ...
}
```

| Source | Example | Usage |
|---|---|---|
| Query param `?token=` | `ws://host/ws?token=eyJ...` | Direct browser connection (`new WebSocket(url)`) |
| `Sec-WebSocket-Protocol` | HTTP Header | Client that doesn't want to expose the token in the URL |

> **Security Note:** tokens in query params are logged by the server and stored in browser history. The header `Sec-WebSocket-Protocol` is preferable for production, but the query param is kept for convenience during development.

### Validation and Client Creation

After validating the JWT (even if `jwtManager.ValidateToken` used by the REST middleware):

```go
claims, err := h.jwtManager.ValidateToken(tokenStr)
// ... error → 401

client := &Client{
    UserID: claims.UserID,   // From JWT
    Login:  claims.Login,     // From JWT
    Send:   make(chan []byte, 256),
    Hub:    h.hub,
}

h.hub.Connect(client)            // Registers in the Hub, broadcasts "join"
go h.writePump(client, conn)     // Write goroutine (ping + broadcast)
go h.readPump(client, conn)      // Read goroutine (messages from client)
```

### WebSocket Client

```go
type Client struct {
    UserID int
    Login  string
    Send   chan []byte    // Buffer for 256 messages
    Hub    *Hub
}
```

The `UserID` and `Login` come **directly from the JWT** — there is no database query during the upgrade. This keeps the upgrade fast and avoids an extra round-trip.

### WebSocket Upgrader

```go
var upgrader = websocket.Upgrader{
    ReadBufferSize:  1024,
    WriteBufferSize: 1024,
    CheckOrigin: func(r *http.Request) bool {
        return true  // MVP: accepts any origin
    },
}
```

**Attention:** `CheckOrigin` returning `true` is safe only for local dev. In production, validate the origin against a whitelist.

### Time Constants

| Constant | Value | Purpose |
|---|---|---|
| `writeWait` | 10s | Timeout to write a message |
| `pongWait` | 60s | Maximum time waiting for pong from client |
| `pingPeriod` | 30s | Interval of sending ping (must be < pongWait) |
| `maxMessageSize` | 6144 | 6KB maximum per message read |

### Connection Lifecycle

```
Upgrade → Connect(Hub) → readPump (loop) + writePump (loop)
                              │                    │
                         messages from       ping every 30s
                         clients → broadcast  broadcast to client
                              │                    │
                         Disconnect(Hub) ←── connection fails/drops
                         broadcast "leave"
```


## Routes and Auth — Summary Table

| Route | Auth | Method |
|---|---|---|
| `/api/auth/42/callback` | None (exchanges code for JWT) | GET |
| `/api/auth/dev/login` | None (only exists with `DEV_MODE=true`) | GET |
| `/metrics` | None | GET |
| `/api/messages` | `JWTMiddleware` → `Authorization: Bearer <jwt>` | GET |
| `/api/users/{id}` | `JWTMiddleware` → `Authorization: Bearer <jwt>` | GET |
| `/api/users/{id}/stats` | `JWTMiddleware` → `Authorization: Bearer <jwt>` | GET |
| `/ws` | Internal validation: `?token=<jwt>` or `Sec-WebSocket-Protocol` | GET (Upgrade) |


## Dependencies

```go
// go.mod
github.com/go-chi/chi/v5 v5.3.0       // Router + middleware chain
github.com/golang-jwt/jwt/v5 v5.3.1    // JWT creation/validation
github.com/gorilla/websocket v1.5.3     // WebSocket upgrade + pumps
```

No external OAuth2 dependency — manual implementation with `net/http`.