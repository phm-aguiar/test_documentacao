# Message (Modelo de Mensagem)

## Definição

**Message** é o modelo de dados que representa uma mensagem no chat do 42 Chat. O pacote `model` define duas structs relacionadas:

- **`Message`**: modelo de persistência com ID UUID v4 gerado pelo PostgreSQL, UserID, Login (preenchido via JOIN), Content com CHECK constraint ≤5000 no banco, CreatedAt com timezone, e DeletedAt para soft delete (nunca hard delete).
- **`WSMessage`**: payload JSON trafegado no protocolo [`WebSocket`](websocket.md) — usado tanto inbound (mensagens do cliente) quanto outbound (broadcasts para todos os clients). Campos incluem Type (`"message"` ou `"system"`), ID, UserID, Login, ImageURL, Content, Token (JWT no connect inicial) e CreatedAt em ISO8601.

## No Projeto

### Fluxo de uma mensagem

1. **Inbound**: O [`Client`](client.md) lê JSON do WebSocket → decodifica como `WSMessage` → valida `Type == "message"` e `len(Content) ≤ 5000` → persiste via `InsertMessage` no PostgreSQL → dispara broadcast de estatísticas.
2. **Enriquecimento**: O readPump cria um `WSMessage` outbound com metadados do autor (`ID`, `UserID`, `Login`, `CreatedAt` formatado como RFC3339).
3. **Broadcast**: O [`Hub`](hub.md) serializa o `WSMessage` outbound via `json.Marshal` e envia para todos os clients.
4. **Soft delete**: Mensagens deletadas têm `DeletedAt` populado — nunca são removidas fisicamente do banco (hard delete não existe no modelo).

### WSMessage — Campos

<table>
  <thead>
    <tr>
      <th>Campo</th>
      <th>JSON</th>
      <th>Direção</th>
      <th>Descrição</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Type</td>
      <td>"type"</td>
      <td>ambos</td>
      <td>"message" para chat, "system" para eventos</td>
    </tr>
    <tr>
      <td>ID</td>
      <td>"id"</td>
      <td>outbound</td>
      <td>UUID v4 da mensagem persistida</td>
    </tr>
    <tr>
      <td>UserID</td>
      <td>"user_id"</td>
      <td>outbound</td>
      <td>ID do autor (da API 42)</td>
    </tr>
    <tr>
      <td>Login</td>
      <td>"login"</td>
      <td>outbound</td>
      <td>Login do autor</td>
    </tr>
    <tr>
      <td>ImageURL</td>
      <td>"image_url"</td>
      <td>outbound</td>
      <td>URL da foto de perfil da 42</td>
    </tr>
    <tr>
      <td>Content</td>
      <td>"content"</td>
      <td>ambos</td>
      <td>Texto da mensagem (inbound) ou payload do sistema (outbound)</td>
    </tr>
    <tr>
      <td>Token</td>
      <td>"token"</td>
      <td>inbound</td>
      <td>JWT no connect inicial</td>
    </tr>
    <tr>
      <td>CreatedAt</td>
      <td>"created_at"</td>
      <td>outbound</td>
      <td>Timestamp ISO8601</td>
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
      <td>`internal/model/message.go`</td>
      <td>Definição das structs Message e WSMessage (29 linhas)</td>
    </tr>
  </tbody>
</table>