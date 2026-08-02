---
resumo: "O WebSocket Production de 42 Chat usa ping/pong frames para keepalive, com uma frequência de envio a cada 30 segundos e um prazo de resposta de 60 segundos. Se o pong não chegar no prazo, a conexão é encerrada."
---

# WebSocket Production — Ping/Pong, Reconnect, Scaling & Rate Limiting

Referência de padrões de produção para a camada WebSocket do 42 Chat. Baseado no código real em `internal/ws/handler.go`, `internal/ws/hub.go` e `internal/db/queries.go`.

base_confidence: 0.5
lifecycle: draft

## Ping/Pong Keepalive

### Como funciona o protocolo

O protocolo de keepalive do 42 Chat usa o mecanismo nativo de **ping/pong frames** do RFC 6455 (WebSocket). São frames de controle no nível do protocolo — não são mensagens de aplicação, não trafegam como JSON e são tratados automaticamente pelo gorilla/websocket.

```
writePump (goroutine)                    readPump (goroutine)
      │                                        │
      │  ping frame ──────────────────────────>│
      │  (a cada 30s)                          │ pongHandler renova
      │                                        │ deadline +60s
      │  <────────────────────────── pong frame│
      │                                        │
      │  Se pong não chegar em 60s:            │
      │  ReadMessage() retorna erro            │
      │  → readPump encerra                    │
      │  → Disconnect + conn.Close()           │
```

### Ciclo de vida detalhado

**1. Inicialização (`readPump`) — `handler.go:93-104`**

```go
func (h *Handler) readPump(client *Client, conn *websocket.Conn) {
    defer func() {
        h.hub.Disconnect(client)  // Remove do Hub, fecha Send chan
        conn.Close()              // Fecha conexão TCP
    }()

    conn.SetReadLimit(maxMessageSize)             // 6144 bytes
    conn.SetReadDeadline(time.Now().Add(pongWait)) // Timeout inicial: 60s
    conn.SetPongHandler(func(string) error {
        conn.SetReadDeadline(time.Now().Add(pongWait)) // Renova +60s
        return nil
    })
    // ... loop de leitura
}
```

**2. Envio de ping (`writePump`) — `handler.go:157-186`**

```go
func (h *Handler) writePump(client *Client, conn *websocket.Conn) {
    ticker := time.NewTicker(pingPeriod) // 30s
    defer func() {
        ticker.Stop()
        conn.Close()
    }()

    for {
        select {
        case message, ok := <-client.Send:
            // Mensagem de broadcast — writeWait = 10s
            conn.SetWriteDeadline(time.Now().Add(writeWait))
            conn.WriteMessage(websocket.TextMessage, message)

        case <-ticker.C:
            // Ping periódico — writeWait = 10s
            conn.SetWriteDeadline(time.Now().Add(writeWait))
            conn.WriteMessage(websocket.PingMessage, nil)
        }
    }
}
```

**3. Timeout e desconexão**

Quando o client não responde ao ping com pong dentro de `pongWait` (60s), o `ReadMessage()` retorna erro. O defer do `readPump` executa:

1. `hub.Disconnect(client)` — remove do mapa de clients, fecha `client.Send`, broadcast "leave"
2. `conn.Close()` — fecha a conexão TCP

O `writePump` detecta o canal fechado (`!ok` no `case message`) e encerra.

### Por que o design funciona

- **Ping/Pong são nativos do protocolo** — o browser responde automaticamente, sem código JavaScript extra
- **`pingPeriod` < `pongWait`** — o client sempre tem ~30s de margem para responder (60s timeout - 30s intervalo = 30s de folga)
- **Deadline renovado no pong handler** — cada pong reseta o relógio, mantendo a conexão viva indefinidamente enquanto o client responder
- **WriteWait separado** — mesmo que o ping falhe, o timeout de escrita é curto (10s), evitando goroutines zumbis
- **Sem mensagens "ping" na aplicação** — zero tráfego JSON para keepalive, apenas frames de controle binários

### O que NÃO está implementado

- **Heartbeat no client** — o servidor não espera pings do client, apenas envia e espera pongs. Se o client quiser detectar conexão morta, precisa implementar seu próprio timeout de inatividade.
- **Reaproveitamento de conexão** — quando a conexão cai, não há tentativa de reconexão no servidor. A responsabilidade é do client (ver seção Reconnection).

base_confidence: 0.5
lifecycle: draft

## Scaling Multi-Instance

### Desafio: Broadcast Local vs Multi-Instance

O Hub atual (`internal/ws/hub.go`) mantém os clients em um mapa em memória:

```go
type Hub struct {
    mu      sync.RWMutex
    clients map[*Client]bool  // Em memória — apenas este processo
    // ...
}
```

Quando há **múltiplas instâncias do servidor** (ex: 3 pods Kubernetes), um `Broadcast()` na instância A só alcança os clients conectados a A. Clients conectados às instâncias B e C não recebem a mensagem.

```
┌──────────────┐       ┌──────────────┐       ┌──────────────┐
│  Instância A │       │  Instância B │       │  Instância C │
│  Hub.local   │       │  Hub.local   │       │  Hub.local   │
│  [C1, C2]    │       │  [C3]        │       │  [C4, C5]    │
└──────┬───────┘       └──────┬───────┘       └──────┬───────┘
       │                      │                      │
       └──────────────────────┼──────────────────────┘
                              │
                    ┌─────────▼─────────┐
                    │   Redis Pub/Sub   │
                    │   channel: "ws"   │
                    └───────────────────┘
```

### Solução: Redis Pub/Sub + PostgreSQL

**Arquitetura proposta** (padrão, não implementado no código atual):

```
                      PostgreSQL
                   (source of truth)
                    ┌───────────┐
                    │ messages  │
                    │ users     │
                    └─────┬─────┘
                          │ INSERT/SELECT
          ┌───────────────┼───────────────┐
          │               │               │
    ┌─────▼─────┐   ┌─────▼─────┐   ┌─────▼─────┐
    │ Instance A│   │ Instance B│   │ Instance C│
    │ Hub       │   │ Hub       │   │ Hub       │
    │ readPump  │   │ readPump  │   │ readPump  │
    └─────┬─────┘   └─────┬─────┘   └─────┬─────┘
          │               │               │
          │    SUBSCRIBE "chat:messages"   │
          └───────────────┼───────────────┘
                          │
                   ┌──────▼──────┐
                   │    Redis    │
                   │  Pub/Sub    │
                   └─────────────┘
```

**Fluxo de mensagem cross-instance**:

1. Client C1 (conectado à Instância A) envia mensagem
2. `readPump` da Instância A:
   - **Persiste no PostgreSQL** — `queries.InsertMessage()` → source of truth
   - **Publica no Redis** — `PUBLISH chat:messages <msg_json>`
   - **Broadcast local** — `hub.Broadcast()` → clients da Instância A
3. Instâncias B e C, que assinam `chat:messages`, recebem a mensagem do Redis
4. Cada instância faz **broadcast local** para seus próprios clients

**Pseudocódigo da integração**:

```go
type Hub struct {
    mu      sync.RWMutex
    clients map[*Client]bool
    redis   *redis.Client          // Adicionado
    queries *db.Queries
}

func (h *Hub) StartRedisSubscriber() {
    pubsub := h.redis.Subscribe(ctx, "chat:messages")
    defer pubsub.Close()

    for msg := range pubsub.Channel() {
        var wsMsg model.WSMessage
        json.Unmarshal([]byte(msg.Payload), &wsMsg)
        h.Broadcast(&wsMsg) // Broadcast apenas para clients locais
    }
}
```

**Por que PostgreSQL é source of truth e Redis é apenas transporte:**

| Responsabilidade | PostgreSQL | Redis Pub/Sub |
|---|---|---|
| Persistência | ✅ Durabilidade, ACID | ❌ Fire-and-forget |
| Histórico | ✅ `SELECT * FROM messages` | ❌ Sem histórico |
| Soft delete | ✅ `UPDATE deleted_at` | ❌ |
| Mensagens em trânsito | — | ✅ Sub-milissegundo, at-most-once |
| Broadcast multi-instance | ❌ | ✅ |

**Cuidados**:

- Se o Redis cair, broadcasts cross-instance são perdidos, mas mensagens já estão persistidas no PostgreSQL
- Clients podem perder mensagens em trânsito durante failover — o client deve buscar `/api/messages` no reconnect para preencher o gap
- Cada instância deve usar um Redis connection pool separado

base_confidence: 0.5
lifecycle: draft

## Rate Limiting por Client

### Rate limiting implícito (atual)

O 42 Chat não implementa rate limiting explícito (token bucket, sliding window), mas possui **backpressure implícito**:

**1. Limite de tamanho de mensagem (`readPump`)**

```go
conn.SetReadLimit(maxMessageSize)  // 6144 bytes por frame
// ...
if len(inbound.Content) > 5000 {
    continue  // Descarta mensagens com conteúdo > 5000 chars
}
```

Mensagens que excedem o limite são descartadas silenciosamente.

**2. Buffer de saída com backpressure (`writePump`)**

```go
client := &Client{
    Send: make(chan []byte, 256), // Buffer de 256 mensagens
}
```

No `Broadcast()`:

```go
for client := range h.clients {
    select {
    case client.Send <- data:
        // Sucesso
    default:
        // Buffer cheio — descarta mensagem para este client
        log.Printf("[ws] descartando msg para %s (buffer cheio)", client.Login)
    }
}
```

Se um client não consegue consumir mensagens rápido o suficiente, mensagens são descartadas **apenas para aquele client** — outros clients não são afetados.

**3. Write timeout**

```go
conn.SetWriteDeadline(time.Now().Add(writeWait)) // 10s por mensagem
```

Se o client travar por >10s, a escrita falha e a goroutine `writePump` encerra, fechando a conexão.

### Rate limiting explícito (recomendado para produção)

Para hardening em produção, implementar um **token bucket por client** no `readPump`:

```go
type Client struct {
    UserID    int
    Login     string
    Send      chan []byte
    Hub       *Hub
    limiter   *rate.Limiter          // golang.org/x/time/rate
}

// No readPump, antes de processar a mensagem:
if !client.limiter.Allow() {
    // Rate limit excedido — descarta ou envia warning
    continue
}
```

**Limites sugeridos**:

| Métrica | Limite | Justificativa |
|---|---|---|
| Mensagens por segundo | 5 msg/s | Chat humano — digitação normal ~1-2 msg/s |
| Burst | 10 | Permite rajada curta (colar texto, spam rápido) |
| Conexões por IP | 10 | Previne um único IP de exaurir file descriptors |
| Conexões por user | 3 | Um user pode ter múltiplas abas, mas não dezenas |

base_confidence: 0.5
lifecycle: draft

## Resumo de Boas Práticas

### O que já está implementado ✅

- [x] **Ping/Pong keepalive** — `pingPeriod=30s`, `pongWait=60s`, `writeWait=10s`
- [x] **Soft delete** — `deleted_at` no PostgreSQL, queries filtram `WHERE deleted_at IS NULL`
- [x] **Cursor pagination** — `SELECT ... WHERE created_at < $1 ORDER BY created_at DESC LIMIT $2`
- [x] **Backpressure** — buffer de 256 mensagens por client, descarte com log
- [x] **Validação de tamanho** — duas camadas (frame + conteúdo + CHECK constraint)
- [x] **JWT no upgrade** — validação antes do `Upgrade()`
- [x] **Graceful shutdown** — `Hub.Shutdown()` envia mensagem "shutdown" para todos os clients

### O que precisa de hardening para produção ⚠️

- [ ] **CheckOrigin restritivo** — substituir `return true` por whitelist de origens
- [ ] **Rate limiting explícito** — token bucket por client (5 msg/s, burst 10)
- [ ] **Redis Pub/Sub** — para broadcast cross-instance em multi-pod
- [ ] **Reconnection state** — client-side com exponential backoff + jitter
- [ ] **Métricas** — Prometheus: `ws_connections_active`, `ws_messages_total`, `ws_errors_total`
- [ ] **TLS** — `wss://` em produção (terminação no load balancer ou no servidor)
- [ ] **Log sanitization** — tokens não devem aparecer em logs (query param `?token=` é problemático)
- [ ] **Max connections** — limite global de conexões para evitar exaustão de file descriptors

---
base_confidence: 0.5
lifecycle: draft

## Dependências

```go
// go.mod
github.com/gorilla/websocket v1.5.3  // WebSocket upgrade, read/write pumps, ping/pong
github.com/golang-jwt/jwt/v5 v5.3.1  // JWT validation no upgrade
github.com/lib/pq v1.10.9            // PostgreSQL driver (persistência de mensagens)
```