# JWT (JSON Web Token)

## Definição

**JWT** (JSON Web Token) é o mecanismo de autenticação interna do 42 Chat. O `JWTManager` (pacote `auth`) gera tokens assinados com **HMAC-SHA256 (HS256)** e expiração de **12 horas**. Cada token carrega claims customizadas com `UserID` e `Login` do usuário, mais os claims padrão `iss` (issuer: `"42chat"`), `iat` (issued at) e `exp` (expiration).

## No Projeto

### Geração

O token é gerado após autenticação bem-sucedida via [`OAuth2`](oauth2.md) (callback `/api/auth/42/callback`):

```go
// cmd/server/main.go — callback OAuth2
user, err := oauth2.ExchangeCode(code)
token, err := jwtManager.GenerateToken(user.ID, user.Login)
// Retorna JSON: {"token": "...", "user": {"id":..., "login":..., "image_url":...}}
```

O frontend armazena o token e o envia em requests subsequentes:

- **HTTP**: header `Authorization: Bearer <token>` → validado pelo middleware `JWTMiddleware`.
- **WebSocket**: query param `?token=<jwt>` ou header `Sec-WebSocket-Protocol` → validado no `Handler.ServeHTTP` antes do upgrade.

### Validação

O `ValidateToken` usa `jwt.ParseWithClaims` com verificação de algoritmo (`SigningMethodHMAC`) para prevenir ataques de algorithm confusion:

```go
func (m *JWTManager) ValidateToken(tokenStr string) (*Claims, error) {
    token, err := jwt.ParseWithClaims(tokenStr, &Claims{},
        func(t *jwt.Token) (interface{}, error) {
            if _, ok := t.Method.(*jwt.SigningMethodHMAC); !ok {
                return nil, fmt.Errorf("método de assinatura inesperado: %v", t.Header["alg"])
            }
            return m.secret, nil
        })
    // ...
}
```

### Claims

<table>
  <thead>
    <tr>
      <th>Claim</th>
      <th>JSON</th>
      <th>Descrição</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>`iss`</td>
      <td>`"iss"`</td>
      <td>Issuer fixo: `"42chat"`</td>
    </tr>
    <tr>
      <td>`iat`</td>
      <td>`"iat"`</td>
      <td>Timestamp de emissão (UTC)</td>
    </tr>
    <tr>
      <td>`exp`</td>
      <td>`"exp"`</td>
      <td>Expiração: `iat + 12h`</td>
    </tr>
    <tr>
      <td>`user_id`</td>
      <td>`"user_id"`</td>
      <td>ID do usuário na API 42</td>
    </tr>
    <tr>
      <td>`login`</td>
      <td>`"login"`</td>
      <td>Login do usuário</td>
    </tr>
  </tbody>
</table>

### Middleware

O `JWTMiddleware` (em `internal/auth/middleware.go`) extrai o token do header `Authorization`, valida, e injeta `UserID` e `Login` no contexto da request. Rotas autenticadas (`/api/messages`, `/api/users/*`) são protegidas por esse middleware via `chi.Group`.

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
      <td>`internal/auth/jwt.go`</td>
      <td>JWTManager: GenerateToken e ValidateToken (63 linhas)</td>
    </tr>
    <tr>
      <td>`internal/auth/jwt_test.go`</td>
      <td>Testes unitários de geração e validação</td>
    </tr>
    <tr>
      <td>`internal/auth/middleware.go`</td>
      <td>Middleware HTTP que valida JWT nas requests</td>
    </tr>
  </tbody>
</table>

## Síntese

- [[synthesis/oauth2×jwt|OAuth2 × JWT]] — Análise cruzada do fluxo authorization code → token interno