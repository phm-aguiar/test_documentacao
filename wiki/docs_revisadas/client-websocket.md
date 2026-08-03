# Client (WebSocket Client)

## Definition

The **Client** is a struct that represents an active WebSocket connection in the 42 Chat. Each client carries the `UserID` and `Login` of the authenticated user, a `Send` channel (a buffer for 256 messages) for outbound communication, and a reference to the [`Hub`](hub.md) it belongs to. The lifecycle of the client is managed by two goroutines — `readPump` (reading inbound messages) and `writePump` (sending outbound messages + keepalive).

## In the Project

The Client is created in `Handler.ServeHTTP` after validating the [`JWT`](jwt.md) and upgrading HTTP to [`WebSocket`](websocket.md):

```go
client := &Client{
    UserID: claims.UserID,
    Login:  claims.Login,
    Send:   make(chan []byte, 256),
    Hub:    h.hub,
}
h.hub.Connect(client)
go h.writePump(client, conn)
go h.readPump(client, conn)
```

### readPump

The `readPump` goroutine is responsible for:

1. **Reading messages** from the WebSocket (6KB limit).
2. **Decoding** inbound JSON as `model.WSMessage`.
3. **Validating** type (`"message"`) and content size (≤5000).
4. **Persisting** the message in PostgreSQL via `InsertMessage`.
5. **Triggering a broadcast** of statistics with debounce (`BroadcastUserStatsChanged`).
6. **Enriching** the message with author metadata (ID, login, timestamp) and broadcasting it to all clients.

When the connection closes (read error, normal close, going away), `readPump` calls `Hub.Disconnect(client)` and closes the TCP connection.

### writePump

The `writePump` goroutine is responsible for:

1. **Listening** on the `client.Send` channel and writing messages to the WebSocket.
2. **Ping keepalive** every 30 seconds (with pong handler in readPump resetting deadline to 60s).
3. **Deadlines**: `writeWait` of 10s per message, `pingPeriod` of 30s, `pongWait` of 60s.
4. **Closing** the connection when the Hub closes the `Send` channel (sending CloseMessage).

## File(s)

<table>
  <thead>
    <tr>
      <th>File</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>`internal/ws/handler.go`</td>
      <td>Handler with readPump, writePump and HTTP→WS upgrade (186 lines)</td>
    </tr>
    <tr>
      <td>`internal/ws/handler_test.go`</td>
      <td>Integration tests for the handler</td>
    </tr>
  </tbody>
</table>