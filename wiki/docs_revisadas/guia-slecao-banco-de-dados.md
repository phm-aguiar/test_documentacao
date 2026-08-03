# Database Types

| Type | Examples | Best For |
|------|----------|----------|
| **Relational** | PostgreSQL, MySQL | Transactions, complex queries, relationships |
| **Document** | MongoDB, Firestore | Flexible schemas, rapid iteration |
| **Key-Value** | Redis, DynamoDB | Caching, sessions, high throughput |
| **Time-Series** | TimescaleDB, InfluxDB | Metrics, IoT, analytics |
| **Graph** | Neo4j, Neptune | Relationships, social networks |
| **Search** | Elasticsearch, Meilisearch | Full-text search, logs |

## Relational (PostgreSQL, MySQL)

```
Best For:
- Financial transactions (ACID compliance)
- Complex queries with joins
- Data integrity requirements
- Structured, predictable schemas

When to Avoid:
- Highly variable schemas
- Massive horizontal scaling needs
- Simple key-value access patterns
```

<table>
  <thead>
    <tr>
      <th>Feature</th>
      <th>PostgreSQL</th>
      <th>MySQL</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>JSON support</td>
      <td>Excellent (JSONB)</td>
      <td>Good (JSON)</td>
    </tr>
    <tr>
      <td>Full-text search</td>
      <td>Built-in</td>
      <td>Basic</td>
    </tr>
    <tr>
      <td>Extensions</td>
      <td>Rich ecosystem</td>
      <td>Limited</td>
    </tr>
    <tr>
      <td>Replication</td>
      <td>Streaming, logical</td>
      <td>Statement, row-based</td>
    </tr>
  </tbody>
</table>

## Document (MongoDB, Firestore)

```
Best For:
- Flexible, evolving schemas
- Hierarchical data (nested documents)
- Rapid prototyping
- Content management

When to Avoid:
- Complex transactions across documents
- Heavy relational queries
- Strict schema requirements
```

## Key-Value (Redis, DynamoDB)

```
Best For:
- Session storage
- Caching layer
- Real-time leaderboards
- Rate limiting counters

When to Avoid:
- Complex queries
- Relational data
- Large value sizes (>1MB)
```

## Time-Series (TimescaleDB, InfluxDB)

```
Best For:
- Metrics and monitoring
- IoT sensor data
- Financial tick data
- Event logging with timestamps

When to Avoid:
- Frequent updates to existing records
- Complex relational queries
- Non-time-based access patterns
```

## Decision Matrix

<table>
  <thead>
    <tr>
      <th>Requirement</th>
      <th>Recommended</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>ACID transactions</td>
      <td>PostgreSQL, MySQL</td>
    </tr>
    <tr>
      <td>Flexible schema</td>
      <td>MongoDB, Firestore</td>
    </tr>
    <tr>
      <td>High-speed caching</td>
      <td>Redis</td>
    </tr>
    <tr>
      <td>Time-series data</td>
      <td>TimescaleDB, InfluxDB</td>
    </tr>
    <tr>
      <td>Social relationships</td>
      <td>Neo4j</td>
    </tr>
    <tr>
      <td>Full-text search</td>
      <td>Elasticsearch</td>
    </tr>
    <tr>
      <td>Serverless scale</td>
      <td>DynamoDB, Firestore</td>
    </tr>
  </tbody>
</table>

## Quick Reference

<table>
  <thead>
    <tr>
      <th>Question</th>
      <th>If Yes →</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Need ACID transactions?</td>
      <td>Relational (PostgreSQL)</td>
    </tr>
    <tr>
      <td>Schema changes frequently?</td>
      <td>Document (MongoDB)</td>
    </tr>
    <tr>
      <td>Sub-millisecond reads?</td>
      <td>Key-Value (Redis)</td>
    </tr>
    <tr>
      <td>Time-based queries?</td>
      <td>Time-Series</td>
    </tr>
    <tr>
      <td>Traversing relationships?</td>
      <td>Graph (Neo4j)</td>
    </tr>
    <tr>
      <td>Full-text search primary?</td>
      <td>Elasticsearch</td>
    </tr>
  </tbody>
</table>