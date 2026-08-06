# Thinking × Go

## The Connection

Go is a language that emphasizes discipline—`gofmt` eliminates style debates,
explicit error handling exposes failures, small interfaces promote minimalist design.
Thinking tools (socratic questioning, bias inventory, pre-mortem analysis) apply the same discipline to reasoning, not code. ^[inferred]

Together, they create a development cycle where both the code and its decisions withstand scrutiny.

## Where They Are

| Thinking Tool | Application in Go |
|---|---|
| Socratic Questioning | "Why does this interface have 5 methods? What assumptions are we making about the caller?" |
| Cognitive Bias Inventory | "Are you choosing `sync.Mutex` because of familiarity or because `sync.RWMutex` doesn't suffice?" |
| Pre-Mortem Analysis | "If this code leaks goroutines in production, how will we detect it?" |
| Dialectic Synthesis | "What is the strongest argument against using channels instead of mutexes here?" |
| Evidence Audit | "Does this benchmark truly prove optimization works, or is the setup biased?" |

## Cross-cutting Insight

Traditional Go Code Review focuses on style and correctness. Adding a layer of thinking tools transforms review into an audit of decisions: not just "is this code idiomatic?", but "does this design decision survive a pre-mortem?" ^[inferred]

**Pattern: "Go Review ++"**

1. **Traditional Code Review** — `gofmt`, `go vet`, idiomatic, error handling
2. **Socratic Pass** — question each interface and design decision
3. **Bias Pass** — identify biases: familiarity bias (using what you know), over-engineering bias (preparing for scalability prematurely)
4. **Pre-mortem Pass** — "If we deploy on Friday at 18, what breaks?"

## Tensions and Trade-offs

- **Time:** Traditional code review is already costly. Adding three thinking passes doubles the time. Reserve for PRs with high impact (new API, concurrency change). ^[inferred]
- **Right Tool:** Not every PR needs all four passes. Use the [Mode Selection Guide](references/mode-selection-guide) to calibrate.

## Open Questions

- How can we integrate thinking tools into CI/CD? (e.g., pre-mortem checklist as a merge gate)
- Can `golangci-lint` be extended with rules for bias detection?
- Would Times Go adopt "Socratic Review" as standard practice?

## Related

- Go Code Review
- Go Style Guide
- Socratic Questioning
- Cognitive Bias Inventory
- Pre-Mortem Analysis
- Thinking × Architecture
- [Go Tooling Ecosystem](synthesis/go-tooling-ecosystem) — Gradient from automatic to deliberative tooling in the Go ecosystem