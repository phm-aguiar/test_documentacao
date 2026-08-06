# Thinking × Architecture

## The Connection

Decisions of architecture are exercises in reasoning under uncertainty. Each ADR (ADR Template) is a hypothesis about the future of the system. Tools of thinking—socratic, adversarial, pre-mortem—are applied to these hypotheses as scientific methods. ^[inferred]

Without them, ADRs become retrospective justifications. With them, each ADR survives a mini trial of fire before being committed.

## Where They Are Found

Each tool of thinking maps to a phase in the architectural decision:

| Tool | Decision Phase | Key Question |
|---|---|---|
| references/[[socratic-questioning|Socratic Questioning]] | Problem Exploration | "What premises are we assuming?" |
| Dialectic Synthesis | Evaluation of Alternatives | "Which is the strongest argument against our choice?" |
| Pre-Mortem | Validation of Design | "Why would this fail in 6 months?" |
| references/[[red-team-adversarial|Red Team]] | Security Stress-Test | "How would an adversary break this?" |
| Bias Inventory | Review of ADR | "Which biases are distorting this decision?" |

## Cross-cutting Insight

An ADR that has passed through socratic questioning + pre-mortem + red team is qualitatively different from one written directly. The first carries evidence that alternatives were considered and risks were anticipated. The second is an intention note. ^[inferred]

**Recommended Pattern:** For high-impact ADRs (bank change, architecture choice, make-vs-buy decision), execute the full cycle:

1. **Write the draft of the ADR** (context, decision, alternatives).
2. **Pass through socratic questioning** — document responses as "Validated Premises" in the ADR.
3. **Run a Pre-Mortem** — document identified risks as "Mitigations" in the ADR.
4. **If security-critical, run the red team**.
5. **Finalize and review with Bias Inventory**.

## Tensions and Trade-offs

- **Time Cost:** The full cycle can take hours. Reserve for Type 1 decisions (irreversible). Type 2 (reversible) decisions may skip the pre-mortem. ^[inferred]
- **Overthinking:** Applying all five tools to every decision leads to analytical paralysis. Use the Mode Selection Guide to calibrate depth.

## Open Questions

- How do we measure the ROI of applying thinking tools in ADRs?
- Is there an "enhanced" ADR format that includes fields for socratic/pre-mortem/red-team?
- In agile teams, who executes the red team role when no dedicated pentester is available?

## Related

- ADR Template
- references/[[system-design|System Design Guide]]
- references/[[socratic-questioning|Socratic Questioning]]
- Pre-Mortem Analysis
- references/[[red-team-adversarial|Red Team Adversarial]]
- Dialectic Synthesis
- Cognitive Bias Inventory
- Mode Selection Guide

---

^ [inferred]: The term "inferred" is used to indicate that the text was not directly provided in the input but added for context or clarification.