```markdown
---
title: Testable Architecture
---

## Fast Feedback

Fast tests enable developers to run them frequently, obtaining quick feedback on their work without losing focus or flow.

## Testability

When designing for testability, ensure that your products and services are composed of loosely-coupled, well-encapsulated components or modules. This decouples your business logic from your infrastructure (often slow and brittle), allowing you to test at various levels with maximum confidence and minimal cost.

### Avoid UI Tests Solely

Ensure that tests can be run without relying solely on the user interface (UI). UI tests are slow, brittle, expensive, and hard to fix. Do not depend exclusively on them.

### Database Testing Considerations

Running tests against a database requires ensuring it is in the expected state before each test to maintain consistency. This prevents tests from interfering with each other and allows them to be executed in any order.

#### Use In-Memory Stubs

We should use some kind of in-memory stub implementation for most of our tests instead of an actual database. From a domain logic perspective, the behavior looks exactly the same. To ensure the stub behaves like the real thing, we can employ [contract tests](https://martinfowler.com/bliki/IntegrationContractTest.html).

## Ports and Adapters

We can think of our database and our stub as two things that can be plugged into a **port**. The application containing the business logic doesn't need to know if it's talking to a stub or the actual database; it is only concerned with this port and storing/retrieving data.

This architecture enables us to run tests using both the stub and the real implementation, providing confidence that the stub behaves like the real thing. By testing the core business logic directly through these ports, we can eliminate much of the slow and brittle IO involved in traditional full-stack tests.

### Hexagonal Architecture

This architectural pattern is known as **ports and adapters** (or [hexagonal architecture](https://en.wikipedia.org/wiki/Hexagonal_architecture_(software))). It allows us to connect our scenarios and unit tests at a lower level, while contract tests provide the confidence needed for such testing.

## Full Stack Tests

You will want to run some full-stack, end-to-end tests that cover the entire stack. These are brittle because one change can break all of them; they are also slow due to IO involved when going through a browser/web service/database.

## Test Pyramid

Focus on having different kinds of tests: lots and lots of unit tests, fewer tests that don't go through heavy infrastructure components, and just a few UI-focused tests. This is known as the [test pyramid](https://martinfowler.com/bliki/TestPyramid.html).

## More Information

For an example of how to implement fast tests (in Node.js), see [subsecondtdd on GitHub](https://github.com/subsecondtdd/todo-subsecond). Alternatively, you can have a look at Aslak's [talk at Devlin 2017](https://skillsmatter.com/skillscasts/9971-testable-software-architecture-with-aslak-hellesoy) or the [slides](https://speakerdeck.com/aslakhellesoy/testable-architecture-devlin-2017).

---

### References

- Martin Fowler: [Integration Contract Test](https://martinfowler.com/bliki/IntegrationContractTest.html)
- Wikipedia: [Hexagonal Architecture](https://en.wikipedia.org/wiki/Hexagonal_architecture_(software))
```

This Markdown document preserves the technical information and structure of the original content while ensuring it is clean, well-structured, and suitable for semantic search.