# Architecture Patterns Comparison

resumo: "O texto explica diferentes padrões arquitetônicos de software, como Monolito, Modular Monolítico, Microservices, Serverless e Event-Driven, cada um com suas vantagens e desvantagens em relação ao tamanho da equipe, complexidade do domínio e outros fatores. O Monolito é ideal para projetos simples com equipes pequenas, enquanto os Microservices são melhores para domínios complexos em grandes organizações."

## Pattern Comparison

<table>
  <thead>
    <tr>
      <th>Pattern</th>
      <th>Best For</th>
      <th>Team Size</th>
      <th>Trade-offs</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Monolith</b></td>
      <td>Simple domain, small team</td>
      <td>1-10</td>
      <td>Simple deploy; hard to scale parts</td>
    </tr>
    <tr>
      <td><b>Modular Monolith</b></td>
      <td>Growing complexity</td>
      <td>5-20</td>
      <td>Module boundaries; still single deploy</td>
    </tr>
    <tr>
      <td><b>Microservices</b></td>
      <td>Complex domain, large org</td>
      <td>20+</td>
      <td>Independent scale; operational complexity</td>
    </tr>
    <tr>
      <td><b>Serverless</b></td>
      <td>Variable load, event-driven</td>
      <td>Any</td>
      <td>Auto-scale; cold starts, vendor lock</td>
    </tr>
    <tr>
      <td><b>Event-Driven</b></td>
      <td>Async processing</td>
      <td>10+</td>
      <td>Loose coupling; debugging complexity</td>
    </tr>
  </tbody>
</table>

## Monolith

```plaintext
┌─────────────────────────────────────┐
│            Application              │
│  ┌─────┐  ┌─────┐  ┌─────┐         │
│  │Users│  │Orders│ │Products│       │
│  └─────┘  └─────┘  └─────┘         │
│  └──────────┬──────────────┘        │
│          Database                    │
└─────────────────────────────────────┘
```

**When to Use**:
- Starting a new project
- Small team (< 10 developers)
- Simple domain
- Rapid iteration needed

**Pros**: Simple deployment, easy debugging, no network latency
**Cons**: Hard to scale independently, technology locked, deployment risk

## Microservices

```plaintext
┌──────────┐  ┌──────────┐  ┌──────────┐
│  Users   │  │  Orders  │  │ Products │
│ Service  │  │ Service  │  │ Service  │
└────┬─────┘  └────┬─────┘  └────┬─────┘
     │             │             │
┌────▼────┐  ┌────▼────┐  ┌────▼────┐
│ User DB │  │Order DB │  │ Prod DB │
└─────────┘  └─────────┘  └─────────┘
```

**When to Use**:
- Large team (20+ developers)
- Complex domain with clear boundaries
- Different scaling requirements per service
- Polyglot technology needs

**Pros**: Independent scaling, team autonomy, fault isolation
**Cons**: Distributed system complexity, eventual consistency, operational overhead

## Event-Driven

```plaintext
┌──────────┐     ┌─────────────┐     ┌──────────┐
│ Producer │────▶│ Message Bus │────▶│ Consumer │
└──────────┘     │  (Kafka)    │     └──────────┘
                 └─────────────┘
                       │
                       ▼
                 ┌──────────┐
                 │ Consumer │
                 └──────────┘
```

**When to Use**:
- Async processing required
- Loose coupling between services
- Event sourcing needs
- High throughput messaging

**Pros**: Decoupled services, scalable, audit trail
**Cons**: Eventual consistency, debugging complexity, message ordering

## CQRS (Command Query Responsibility Segregation)

```plaintext
┌─────────┐         ┌─────────────┐
│ Commands│────────▶│ Write Model │──┐
└─────────┘         └─────────────┘  │
                                     ▼
                              ┌──────────┐
                              │  Events  │
                              └──────────┘
                                     │
┌─────────┐         ┌─────────────┐  │
│ Queries │◀────────│ Read Model  │◀─┘
└─────────┘         └─────────────┘
```

**When to Use**:
- Read/write ratio heavily skewed
- Complex read queries
- Event sourcing architecture
- Different optimization needs

## Quick Reference

<table>
  <thead>
    <tr>
      <th>Requirement</th>
      <th>Recommended Pattern</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Simple CRUD app</td>
      <td>Monolith</td>
    </tr>
    <tr>
      <td>Growing startup</td>
      <td>Modular Monolith</td>
    </tr>
    <tr>
      <td>Enterprise scale</td>
      <td>Microservices</td>
    </tr>
    <tr>
      <td>Variable load</td>
      <td>Serverless</td>
    </tr>
    <tr>
      <td>Async processing</td>
      <td>Event-Driven</td>
    </tr>
    <tr>
      <td>Read-heavy</td>
      <td>CQRS</td>
    </tr>
  </tbody>
</table>