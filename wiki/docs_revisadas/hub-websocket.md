# Hub (WebSocket Hub)

## Definition

The **Hub** is the central component that manages all active WebSocket connections in 42 Chat. It maintains a registry of all [`Client`](client.md)s connected, coordinates message broadcasting, and manages system notifications (join/leave/shutdown). It utilizes a hybrid concurrency model: `sync.RWMutex` for concurrent reading of the clients map + channels `Send` as an output buffer per client.

## In Project

In 42 Chat, the Hub is instantiated in `cmd/server/main.go` during server initialization:

```go
hub := ws.NewHub(queries)
```

It is injected into the [`Handler`](client.md) WebSocket, which uses it for:

- **Connect**: register new clients when a WebSocket connection is established, emitting system broadcast `"join"` with the user's login.
- **Disconnect**: remove clients on connection close, closing the `Send` channel and emitting broadcast `"leave"`.
- **Broadcast**: send a [`Message`](message.md) to all clients simultaneously, with silent discard (non-blocking) for full buffers.
- **BroadcastSystem**: send typed system messages (`"join"`, `"leave"`, `"shutdown"`).
- **Shutdown**: notify all clients about imminent shutdown during graceful shutdown.
- **BroadcastUserStatsChanged**: trigger broadcast of `user_stats_changed` with 2-second debounce — Feature 101, multiple calls to the same `userID` within 2s generate a single broadcast.
- **ConnectionCount**: expose number of active connections for the `/metrics` endpoint.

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
      <td>`internal/ws/hub.go`</td>
      <td>Hub implementation (196 lines)</td>
    </tr>
    <tr>
      <td>`internal/ws/hub_test.go`</td>
      <td>Unit tests for the Hub</td>
    </tr>
  </tbody>
</table>