# SDD × Go

## The Connection

SDD (Spec-Driven Development) and the Go ecosystem share a fundamental value:
**discipline before implementation.** SDD requires spec.md → plan.md → tasks.md before
any line of code. Go requires `gofmt`, naming conventions, explicit error handling —
code discipline before business logic.

Both reduce "interpretation cost": in SDD, the spec eliminates ambiguity between
stakeholders; in Go, tooling (`gofmt`, `go vet`, `golangci-lint`) eliminates
ambiguity among developers. ^[inferred]

## Where They Meet

The SDD pipeline naturally aligns with Go projects:

1. **Spec Phase** — Defines API contracts, data models, and BDD scenarios.
   Maps directly to Go interfaces, structs, and table-driven tests. ^[inferred]
2. **Plan Phase** — ADR captures architectural decisions (Repository pattern,
   dependency injection, [[go-modular-architecture|modular architecture]]).
3. **Task Phase** — DAG of atomic tasks mirrors the Go philosophy of small, focused
  functions.
4. **Implementation Phase** — Table-driven tests and explicit error handling are natural
  checks against the original spec.

## Cross-cutting Insight

The [[go-style-guide|Go Style Guide]] and the SDD pipeline are two sides of the same coin:
one standardizes code, the other standardizes process. Projects adopting both gain:

- **Bidirectional traceability**: spec → plan → task → commit → test. ^[inferred]
- **Contextual code review**: reviewers read linked specs in PRs, not guessing intent.
- **Safe refactoring**: Go's spec + tests ensure behavior doesn't change.

## Tensions and Trade-offs

- **SDD is heavy for simple scripts.** A 50-line Go script does not need a spec.md. SDD shines
  on features with surface API or business logic. ^[inferred]
- **Go favors documentation-in-code** (`godoc`), while SDD favors documentation-before-code.
  They complement each other: the spec says "what", godoc says "how to use". ^[ambiguous]

## Open Questions

- How can `go vet` and `golangci-lint` be integrated as gates in the SDD pipeline?
- Is tasks.md with a DAG overkill for small Go projects?
- Does BDD with Gherkin + Godog fit better than table-driven tests for specs?

## Related

- [[concepts/sdd|SDD]]
- [[concepts/sdd-workflow|SDD Workflow]]
- references/[[go-style-guide|Go Style Guide]]
- Go Modular Architecture
- Go Testing