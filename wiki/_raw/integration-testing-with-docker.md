---
resumo: "O texto descreve o processo de integração do projeto 42_chat usando Docker, abrangendo testes in-memory e end-to-end com PostgreSQL, WebSocket clients e shutdown graciosos. O docker-compose.yml define serviços PostgreSQL e servidor, com dependência condicional para iniciar o servidor apenas quando o banco de dados estiver pronto."
---

# Integration Testing with Docker

How the 42_chat project tests end-to-end flows — from in-memory smoke tests to full server integration with PostgreSQL, WebSocket clients, and graceful shutdown.

base_confidence: 0.5
lifecycle: draft

## Docker Test Lifecycle

### Architecture

```
docker compose up    →  PostgreSQL + Server iniciam
     │
wait healthy         →  pg_isready + server health check
     │
go test ./...        →  testes rodam contra os containers
     │
docker compose down  →  limpeza (opcional: -v para resetar volumes)
```

### docker-compose.yml (Test Perspective)

```yaml
services:
  postgres:
    image: postgres:16-alpine
    container_name: 42chat-postgres
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U chat -d chat"]
      interval: 5s
      timeout: 3s
      retries: 5
    volumes:
      - ./internal/db/migrations:/docker-entrypoint-initdb.d:ro,z

  server:
    build:
      context: .
      dockerfile: Dockerfile
    depends_on:
      postgres:
        condition: service_healthy
    environment:
      DATABASE_URL: postgres://chat:***@postgres:5432/chat?sslmode=disable
      JWT_SECRET: ${JWT_SECRET:-change-me-in-production-please}
```

Key points for testing:

- **`depends_on: condition: service_healthy`** — server only starts after PostgreSQL passes `pg_isready`.
- **Migrations mount** at `/docker-entrypoint-initdb.d` — PostgreSQL auto-executes `001_init.sql` on first startup. New containers get fresh schema automatically.
- **Named volume `pgdata`** — survives `docker compose down` (without `-v`). Use `-v` to reset database state between test runs.

### Typical Test Run Sequence

```bash
# 1. Start infrastructure
docker compose up --build -d

# 2. Wait for healthy (compose does this automatically via depends_on)
docker compose ps  # verify both services are "healthy" / "running"

# 3. Run tests (from project root)
DATABASE_URL="postgres://chat:banana42@localhost:5432/chat?sslmode=disable" \
JWT_SECRET="test-secret" \
  go test ./... -v -count=1

# 4. Optional: run only integration tests
go test ./test/ -v -run TestSmoke

# 5. Tear down
docker compose down        # keep data
docker compose down -v     # wipe database
```

### Subprocess Pattern (Alternative)

For tests that want full control over the server lifecycle, the smoke tests use `exec.Command` to build and run the server binary directly — no compose needed:

```go
// Build
buildCmd := exec.Command("go", "build", "-o", "smoke_test_server", "./cmd/server/")
buildCmd.Dir = ".."
buildCmd.Run()

// Start
serverCmd := exec.Command("../smoke_test_server")
serverCmd.Env = append(os.Environ(),
    "PORT="+port,
    "DATABASE_URL="+dbURL,
    "JWT_SECRET="+jwtSecret,
)
serverCmd.Start()
defer func() {
    serverCmd.Process.Signal(syscall.SIGTERM)
    serverCmd.Process.Kill()
}()
```

This approach avoids Docker entirely — just needs a running PostgreSQL (local or container). The test binary is built and cleaned up within the test function.

base_confidence: 0.5
lifecycle: draft

## WebSocket Testing

### Server Setup with `httptest`

The WebSocket handler tests in `internal/ws/handler_test.go` use `httptest.NewServer` — a real HTTP server that listens on `127.0.0.1:0` (random port):

```go
func setupWSServer(t *testing.T) (*httptest.Server, *Hub, *auth.JWTManager) {
    hub := NewHub(nil)
    jwt := testJWTManager(t)       // auth.NewJWTManager("test-secret")
    queries := testQueries(t)      // fake *db.Queries (no real DB)
    handler := NewHandler(hub, jwt, queries)

    server := httptest.NewServer(http.HandlerFunc(handler.ServeHTTP))
    t.Cleanup(func() { server.Close() })

    return server, hub, jwt
}
```

### Connecting Clients

```go
func connectWSClient(t *testing.T, serverURL string, token string) *websocket.Conn {
    url := wsURL(serverURL) + "?token=" + token
    conn, resp, err := websocket.DefaultDialer.Dial(url, nil)
    if err != nil {
        if resp != nil {
            t.Fatalf("dial: %v (status=%d)", err, resp.StatusCode)
        }
        t.Fatalf("dial: %v", err)
    }
    t.Cleanup(func() { conn.Close() })
    return conn
}
```

### Reading and Verifying Messages

```go
func readWSMessage(t *testing.T, conn *websocket.Conn,
    timeout time.Duration) *model.WSMessage {

    conn.SetReadDeadline(time.Now().Add(timeout))
    _, data, err := conn.ReadMessage()
    if err != nil {
        t.Fatalf("ReadMessage: %v", err)
    }

    var msg model.WSMessage
    if err := json.Unmarshal(data, &msg); err != nil {
        t.Fatalf("unmarshal: %v (raw=%s)", err, string(data))
    }
    return &msg
}
```

### Writing Messages

```go
sendMsg := model.WSMessage{
    Type:    "message",
    Content: "hello from smoke test",
}
sendData, _ := json.Marshal(sendMsg)
conn.WriteMessage(websocket.TextMessage, sendData)
```

### Draining Join Messages

Every connect triggers a "join" system message broadcast to existing clients. Tests drain them before verifying:

```go
// Drain n messages from a WebSocket connection
func skipWSMessage(t *testing.T, conn *websocket.Conn, timeout time.Duration) {
    conn.SetReadDeadline(time.Now().Add(timeout))
    _, _, err := conn.ReadMessage()
    if err != nil {
        t.Fatalf("skip ReadMessage: %v", err)
    }
}

// Example: 3 clients, client[i] receives n-i join messages
for i, conn := range conns {
    for j := 0; j < n-i; j++ {
        skipWSMessage(t, conn, 2*time.Second)
    }
}
```

### Ping/Pong Testing

Test that the server sends pings and the connection stays alive:

```go
func TestWSHandlerPingPong(t *testing.T) {
    if testing.Short() {
        t.Skip("test requires ~35s — use -short=false")
    }
    server, _, jwt := setupWSServer(t)
    token := testToken(t, jwt, 42, "pinguser")
    conn := connectWSClient(t, server.URL, token)
    defer conn.Close()

    // Drain join
    skipWSMessage(t, conn, 2*time.Second)

    // Intercept pings from server
    pingReceived := make(chan struct{}, 2)
    conn.SetPingHandler(func(appData string) error {
        pingReceived <- struct{}{}
        conn.SetWriteDeadline(time.Now().Add(writeWait))
        return conn.WriteMessage(websocket.PongMessage, []byte(appData))
    })

    // Wait for at least one ping
    ctx, cancel := context.WithTimeout(context.Background(), 35*time.Second)
    defer cancel()
    select {
    case <-pingReceived:
        t.Log("ping received from server")
    case <-ctx.Done():
        t.Error("timeout: no ping received in 35s")
    }
}
```

### Graceful Shutdown Test

Verify that `hub.Shutdown()` notifies all connected clients:

```go
func TestWSHandlerGracefulShutdown(t *testing.T) {
    server, hub, jwt := setupWSServer(t)
    n := 2
    conns := make([]*websocket.Conn, n)

    for i := 0; i < n; i++ {
        login := "sduser" + string(rune('A'+i))
        token := testToken(t, jwt, i+10, login)
        conns[i] = connectWSClient(t, server.URL, token)
    }

    // Drain joins
    for i, conn := range conns {
        for j := 0; j < n-i; j++ {
            skipWSMessage(t, conn, 2*time.Second)
        }
    }

    // Trigger shutdown
    hub.Shutdown()

    // Verify all clients received shutdown message
    var wg sync.WaitGroup
    for i, conn := range conns {
        wg.Add(1)
        go func(idx int, c *websocket.Conn) {
            defer wg.Done()
            msg := readWSMessage(t, c, 3*time.Second)
            if msg.Type != "system" || msg.Content != "shutdown" {
                t.Errorf("client %d: bad shutdown msg", idx)
            }
        }(i, conn)
    }
    wg.Wait()
}
```

### Auth Rejection Tests

```go
// Invalid token → 401
func TestWSHandlerAuthRejection(t *testing.T) {
    server, _, _ := setupWSServer(t)
    url := wsURL(server.URL) + "?token=invalid-token"
    _, resp, err := websocket.DefaultDialer.Dial(url, nil)
    if err == nil {
        t.Error("expected auth error, but connection succeeded")
    }
    if resp != nil && resp.StatusCode != http.StatusUnauthorized {
        t.Errorf("status = %d, want %d", resp.StatusCode, http.StatusUnauthorized)
    }
}

// Missing token → 401
func TestWSHandlerMissingToken(t *testing.T) {
    server, _, _ := setupWSServer(t)
    url := wsURL(server.URL)  // no ?token=
    _, resp, err := websocket.DefaultDialer.Dial(url, nil)
    if err == nil {
        t.Error("expected error, but connection succeeded")
    }
    if resp != nil && resp.StatusCode != http.StatusUnauthorized {
        t.Errorf("status = %d, want %d", resp.StatusCode, http.StatusUnauthorized)
    }
}
```

base_confidence: 0.5
lifecycle: draft

## Hub Unit Testing (In-Memory)

The Hub (`internal/ws/hub.go`) is tested **without any network I/O** — clients are structs with `chan []byte` buffers:

### Broadcast Test

```go
func TestHubBroadcast(t *testing.T) {
    hub := NewHub(nil)
    n := 5
    clients := make([]*Client, n)

    for i := 0; i < n; i++ {
        clients[i] = &Client{
            UserID: i + 1,
            Login:  fmt.Sprintf("user%d", i+1),
            Send:   make(chan []byte, 256),
            Hub:    hub,
        }
        hub.Connect(clients[i])
    }

    // Drain join messages (client i receives n-i joins)
    for i, c := range clients {
        for j := 0; j < n-i; j++ {
            <-c.Send
        }
    }

    // Broadcast
    hub.Broadcast(&model.WSMessage{
        Type: "message", Content: "hello everyone",
    })

    // Verify all clients received
    for i, c := range clients {
        select {
        case data := <-c.Send:
            var msg model.WSMessage
            json.Unmarshal(data, &msg)
            if msg.Content != "hello everyone" {
                t.Errorf("client %d: wrong content", i)
            }
        default:
            t.Errorf("client %d: no message received", i)
        }
    }
}
```

### Concurrent Broadcast Test

Tests thread-safety with parallel broadcasters and consumers:

```go
func TestHubBroadcastConcurrent(t *testing.T) {
    hub := NewHub(nil)
    n := 10           // 10 clients
    broadcasters := 4  // 4 goroutines broadcasting
    iterations := 100  // 100 messages each

    // ... connect n clients, drain joins ...

    var wg sync.WaitGroup

    // Consumers
    received := make([]int, n)
    for i := 0; i < n; i++ {
        wg.Add(1)
        go func(idx int) {
            defer wg.Done()
            for range clients[idx].Send {
                received[idx]++
                if received[idx] >= totalMessages {
                    return
                }
            }
        }(i)
    }

    // Broadcasters
    for k := 0; k < broadcasters; k++ {
        wg.Add(1)
        go func(id int) {
            defer wg.Done()
            for i := 0; i < iterations; i++ {
                hub.Broadcast(&model.WSMessage{
                    Type: "message",
                    Content: fmt.Sprintf("msg-%d-%d", id, i),
                })
            }
        }(k)
    }

    wg.Wait()

    for i := 0; i < n; i++ {
        if received[i] < totalMessages {
            t.Errorf("client %d: received %d, want >= %d",
                i, received[i], totalMessages)
        }
    }
}
```

base_confidence: 0.5
lifecycle: draft

## Test File Inventory

| File | Type | Dependencies |
|------|------|-------------|
| `test/smoke_test.go` | Smoke (3 levels) | PostgreSQL, server binary |
| `internal/ws/hub_test.go` | Unit (in-memory) | None |
| `internal/ws/handler_test.go` | Integration (httptest) | Fake DB, JWT |
| `internal/api/auth_test.go` | Unit (table-driven) | None |
| `internal/api/messages_test.go` | Integration | PostgreSQL |
| `internal/api/stats_test.go` | Integration | PostgreSQL |
| `internal/auth/middleware_test.go` | Unit | None |
| `internal/auth/jwt_test.go` | Unit | None |
| `internal/db/queries_test.go` | Integration | PostgreSQL |
| `internal/db/stats_test.go` | Integration | PostgreSQL |
| `internal/model/model_test.go` | Unit | None |
| `internal/config/config_test.go` | Unit | None |

---
base_confidence: 0.5
lifecycle: draft

## Key Principles

1. **Skip, don't fail** — tests that require external services skip gracefully when unavailable.
2. **Cleanup functions** — every setup returns a cleanup function; `defer cleanup()` in the test.
3. **Real connections for integration** — use `httptest.Server` + `gorilla/websocket` for WebSocket tests, not mocks.
4. **In-memory for unit** — Hub tests use channel-based clients, no network.
5. **Table-driven for coverage** — parameterize edge cases in a `[]struct` + `t.Run` loop.
6. **Graceful shutdown always verified** — every integration test checks that shutdown notifies clients and exits cleanly.
7. **`testing.Short()` for slow tests** — ping/pong and deadline tests skip in CI fast mode.