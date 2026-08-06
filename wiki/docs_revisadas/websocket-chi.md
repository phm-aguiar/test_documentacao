# WebSocket × Chi

## The Connection

Chi is a pure HTTP router — each request is independent, stateless, and managed by the `net/http` lifecycle. WebSocket starts as HTTP (upgrade) and then becomes a distinct protocol: full-duplex, stateful, with long-lived goroutines and constant keepalive. The intersection is the moment of **upgrade**: Chi delivers the `*http.Request` to the `ws.Handler`, which performs the transformation from "HTTP request" to "persistent WebSocket connection". ^[extracted]

The 42 Chat resolves this impedance mismatch with two invariants: (1) Chi manages authentication and routing **before** the upgrade, and (2) after the upgrade, the WebSocket takes full control — Chi doesn't know that a connection exists and doesn't interfere. ^[inferred]

## Where They Meet

The only point of contact in the code: `r.Get("/ws", wsHandler.ServeHTTP)`.

```go
// cmd/server/main.go
r.Get("/ws", wsHandler.ServeHTTP)  // Chi registers the route

// internal/ws/handler.go
func (h *Handler) ServeHTTP(w http.ResponseWriter, r *http.Request) {
    // 1. JWT validation (still in the HTTP/Chi world)
    token := r.URL.Query().Get("token")
    claims, err := h.jwtManager.ValidateToken(token)

    // 2. Upgrade — the boundary between worlds
    conn, err := h.upgrader.Upgrade(w, r, nil)
    // From here on, Chi no longer exists for this connection.

    // 3. WebSocket world
    client := &Client{UserID: claims.UserID, Login: claims.Login, ...}
    h.hub.Register(client)
    go client.readPump()   // long-lived goroutine
    go client.writePump()  // long-lived goroutine
}
```

## Cross-cutting Insight

Chi and WebSocket are not architectural competitors — they're **complementary layers** that the 42 Chat uses for distinct purposes. Chi manages REST traffic (historical messages, user stats, OAuth2 callbacks) — short-lived, stateless operations. WebSocket handles real-time traffic (broadcasts, join/leave, user_stats_changed) — long-running, stateful operations. ^[inferred]

**Pattern: "Router-Grade Boundary"**

Chi acts as a boundary guard: it authenticates, authorizes, logs, and then passes control to the WebSocket. This pattern has important implications:

| Responsibility | Owner | Why |
|---|---|---|
| Authentication (JWT) | Chi (middleware) | Reuses `JWTMiddleware` — same logic for REST and WS |
| Rate limiting | Chi (middleware) | Can limit upgrades/s before even opening a connection |
| Logging (RequestID) | Chi (middleware) | `middleware.RequestID` generates ID before the upgrade |
| CORS | Chi (middleware) | Needed for initial HTTP handshake |
| Keepalive (ping/pong) | WebSocket | Responsibility of the protocol, not the router |
| Broadcast | WebSocket (Hub) | Stateful — Chi wasn't made for this |
| Graceful shutdown | Both | Chi stops accepting new connections; WebSocket drains existing ones |

## Tensions and Trade-offs

- **Single point of failure:** The `/ws` endpoint is a single route in Chi. If Chi is overloaded with REST requests, the WebSocket handshake also suffers. Consider separating the WebSocket listener into a separate production environment for high-scale setups. ^[inferred]
- **Duplicated middleware:** `wsHandler.ServeHTTP` manually validates JWT (query param), while REST routes use `JWTMiddleware` (Authorization header). This is necessary because the WebSocket JavaScript API doesn't send custom headers, but creates a parallel validation path that could diverge. ^[extracted]
- **Orphaned goroutines:** If Chi crashes (e.g., `Recoverer` captures a panic), the WebSocket's goroutines (readPump/writePump) may continue running. The `hub.go` implements graceful shutdown with `sync.WaitGroup`, but depends on the `main()` calling `hub.Stop()` — if the crash happens before, the goroutines become orphaned. ^[ambiguous]
- **Always true CheckOrigin:** The `upgrader.CheckOrigin` returns `true` for local MVP. In production with Chi, the primary defense should be `middleware.RealIP` + CORS; the `CheckOrigin` should validate against a whitelist of origins. ^[extracted]

## Open Questions

- Separate the WebSocket listener from the REST listener in production? (port 8080 vs 8081)
- Can the Chi's `JWTMiddleware` be adapted to validate tokens in query parameters as well?
- How does graceful shutdown coordinate between Chi (stopping acceptance) and WebSocket (draining existing connections)?
- Separate metrics: handshake latency (Chi) vs broadcast latency (WebSocket)?

## Related

- [[entities/websocket|WebSocket]] — Protocolo e implementação
- [[entities/chi|Chi]] — Roteador HTTP
- [[entities/hub|Hub]] — Gerenciador de conexões WebSocket
- [[entities/client|Client]] — Conexão WebSocket individual
- WebSocket Production — Ping/pong, scaling, rate limiting
- Auth Integration — Arquitetura de 3 camadas
- Go Chi Router — Padrões de roteamento
- Integration Testing with Docker — Testes end-to-end com WebSocket