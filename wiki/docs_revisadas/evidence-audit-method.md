# Evidence Audit Method

## Core Principle

Karl Popper's key insight: a claim is only meaningful if you can specify what would disprove it. The Evidence Audit mode extracts claims from proposals, designs falsification criteria, assesses evidence quality, identifies cognitive biases, and surfaces competing explanations. The goal is not to disprove — it is to determine whether the evidence actually supports the conclusion.

## Process

1. **Extract claims** — Identify the specific claims being made (explicit and implicit)
2. **Design falsification criteria** — For each claim, specify what would disprove it
3. **Assess evidence quality** — Evaluate the evidence using the GRADE-adapted framework
4. **Identify cognitive biases** — Check for systematic errors in reasoning (defer to `cognitive-bias-inventory.md` for the full inventory)
5. **Surface competing explanations** — Find alternative explanations for the same evidence
6. **Render verdict** — Overall evidence strength with specific recommendations

## Claim Extraction

Proposals contain claims — often implicit. Extract them before evaluating.

### Types of Claims

<table>
  <thead>
    <tr>
      <th>Type</th>
      <th>Example</th>
      <th>Hidden In</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Causal</b></td>
      <td>"X causes Y"</td>
      <td>"Our refactor improved performance"</td>
    </tr>
    <tr>
      <td><b>Predictive</b></td>
      <td>"X will happen"</td>
      <td>"Users will adopt this feature"</td>
    </tr>
    <tr>
      <td><b>Comparative</b></td>
      <td>"X is better than Y"</td>
      <td>"React is the better choice for us"</td>
    </tr>
    <tr>
      <td><b>Existential</b></td>
      <td>"X exists/doesn't exist"</td>
      <td>"There's no alternative that meets our needs"</td>
    </tr>
    <tr>
      <td><b>Universal</b></td>
      <td>"X is always true"</td>
      <td>"Microservices always improve team velocity"</td>
    </tr>
    <tr>
      <td><b>Quantitative</b></td>
      <td>"X is N"</td>
      <td>"This will save 200 hours per quarter"</td>
    </tr>
  </tbody>
</table>

### Extraction Method

For each statement in the proposal:

1. Is this a claim or a definition?
2. If a claim, what type?
3. What evidence is cited (or implied)?
4. What would make this claim false?

### Example Extraction

```
Statement: "Based on our pilot, migrating to Kubernetes will reduce deployment time by 60%."

Claims extracted:
1. The pilot results are representative of production (Predictive)
2. Kubernetes is the cause of the deployment time reduction (Causal)
3. The 60% reduction will persist at scale (Quantitative)
4. Deployment time is the right metric to optimize (Implicit — Comparative)
```

## Falsification Criteria

For each claim, design a test that would disprove it.

<table>
  <thead>
    <tr>
      <th>Claim</th>
      <th>Falsification Criterion</th>
      <th>Test</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>"Users want feature X"</td>
      <td>Fewer than 10% of users engage with X within 30 days</td>
      <td>Feature flag, measure adoption</td>
    </tr>
    <tr>
      <td>"This will scale to 100K users"</td>
      <td>Response time exceeds 500ms at 50K users</td>
      <td>Load test at target scale</td>
    </tr>
    <tr>
      <td>"Migration will take 3 months"</td>
      <td>More than 2 unknown-unknowns discovered in month 1</td>
      <td>Track surprise count during initial phase</td>
    </tr>
    <tr>
      <td>"Framework X is faster"</td>
      <td>Benchmark shows less than 5% difference</td>
      <td>Controlled benchmark on representative workload</td>
    </tr>
    <tr>
      <td>"This will reduce costs"</td>
      <td>Total cost of ownership exceeds current cost within 12 months</td>
      <td>TCO analysis including migration, training, operations</td>
    </tr>
  </tbody>
</table>

### Unfalsifiable Claims (Red Flag)

Some claims cannot be falsified. These are red flags that require immediate attention.

<table>
  <thead>
    <tr>
      <th>Pattern</th>
      <th>Example</th>
      <th>Problem</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Vague outcome</td>
      <td>"This will improve things"</td>
      <td>No measurable criterion</td>
    </tr>
    <tr>
      <td>Moving goalposts</td>
      <td>"It'll work eventually"</td>
      <td>No time boundary</td>
    </tr>
    <tr>
      <td>Circular reasoning</td>
      <td>"This is the best because it's what experts recommend"</td>
      <td>Evidence is the claim restated</td>
    </tr>
    <tr>
      <td>Unfalsifiable hedge</td>
      <td>"This might help in some cases"</td>
      <td>True by definition</td>
    </tr>
  </tbody>
</table>

When you encounter unfalsifiable claims, ask: "What specific, measurable outcome would tell us this worked or didn't work, and by when?"

## Evidence Quality Assessment (GRADE-Adapted)

The GRADE Evidence-to-Decision framework, adapted from medical research to tech/business decisions, provides structured evidence evaluation.

### GRADE Decision Questions

Apply these 9 questions to any proposal:

1. **Is the problem a priority?** Is it worth solving at all?
2. **How substantial are the desirable anticipated effects?** What's the upside?
3. **How substantial are the undesirable anticipated effects?** What's the downside?
4. **What is the certainty of the evidence?** How strong is our basis for believing this?
5. **Is there important uncertainty about how stakeholders value outcomes?** Do different people want different things?
6. **Does the balance of effects favor this option or the alternative?** Net positive or net negative?
7. **How large are the resource requirements?** Total cost of ownership?
8. **Is the option acceptable to key stakeholders?** Will people actually support this?
9. **Is the option feasible to implement?** Can we actually do this?

### Evidence Quality Matrix

<table>
  <thead>
    <tr>
      <th>Dimension</th>
      <th>Strong</th>
      <th>Weak</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Sample size</b></td>
      <td>Large, representative sample</td>
      <td>Single case, anecdote</td>
    </tr>
    <tr>
      <td><b>Recency</b></td>
      <td>Current data (within 12 months)</td>
      <td>Outdated (2+ years)</td>
    </tr>
    <tr>
      <td><b>Relevance</b></td>
      <td>Same domain, same scale</td>
      <td>Different domain or scale</td>
    </tr>
    <tr>
      <td><b>Independence</b></td>
      <td>Multiple independent sources</td>
      <td>Single source or vendor-provided</td>
    </tr>
    <tr>
      <td><b>Methodology</b></td>
      <td>Controlled, reproducible</td>
      <td>Ad hoc, unreproducible</td>
    </tr>
    <tr>
      <td><b>Specificity</b></td>
      <td>Precise metrics and conditions</td>
      <td>Vague or qualitative</td>
    </tr>
  </tbody>
</table>

### Evidence Grading Scale

<table>
  <thead>
    <tr>
      <th>Grade</th>
      <th>Description</th>
      <th>Reliability</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>A</b></td>
      <td>Controlled experiment, large sample, reproducible</td>
      <td>High confidence — proceed</td>
    </tr>
    <tr>
      <td><b>B</b></td>
      <td>Observational data, reasonable sample, consistent with other evidence</td>
      <td>Moderate confidence — proceed with monitoring</td>
    </tr>
    <tr>
      <td><b>C</b></td>
      <td>Case study, small sample, or single source</td>
      <td>Low confidence — needs corroboration before deciding</td>
    </tr>
    <tr>
      <td><b>D</b></td>
      <td>Anecdote, opinion, or vendor marketing material</td>
      <td>Insufficient — do not base decisions on this alone</td>
    </tr>
    <tr>
      <td><b>F</b></td>
      <td>No evidence cited</td>
      <td>Claim is unsupported — flag immediately</td>
    </tr>
  </tbody>
</table>

### Common Weak Evidence Patterns

<table>
  <thead>
    <tr>
      <th>Pattern</th>
      <th>Example</th>
      <th>Why It's Weak</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Survivorship bias</td>
      <td>"Companies using X are successful"</td>
      <td>Ignores companies using X that failed</td>
    </tr>
    <tr>
      <td>Cherry-picked metrics</td>
      <td>"Response time improved 40%"</td>
      <td>Other metrics (error rate, throughput) may have worsened</td>
    </tr>
    <tr>
      <td>Vendor benchmarks</td>
      <td>"Our tool is 3x faster"</td>
      <td>Benchmarks optimized for vendor's strengths</td>
    </tr>
    <tr>
      <td>Appeal to authority</td>
      <td>"Google does it this way"</td>
      <td>Google's constraints are not your constraints</td>
    </tr>
    <tr>
      <td>Anchoring</td>
      <td>"Industry average is X, we're at Y"</td>
      <td>The average may not be the right benchmark</td>
    </tr>
    <tr>
      <td>N=1 generalization</td>
      <td>"It worked at my last company"</td>
      <td>Different context, team, scale, constraints</td>
    </tr>
  </tbody>
</table>

## Competing Explanations (Abductive Reasoning)

For every conclusion, ask: "What else could explain this evidence?"

### Method

1. State the evidence
2. State the proposed explanation
3. Generate 2-3 alternative explanations
4. Compare explanatory power — which explanation accounts for the most evidence with the fewest assumptions?

### Example

```
Evidence: "Deployment failures dropped 50% after adopting tool X."

Proposed explanation: Tool X is better than the old tool.

Alternative explanations:
1. The team also started doing more code review in the same period
2. A particularly error-prone service was retired last month
3. The team gained experience that would have improved results with any tool
4. Deployment frequency dropped (fewer deploys = fewer failures, not better deploys)
```

## Output Template

```markdown
## Evidence Audit: [Proposal/Decision]

### Claims Extracted

| # | Claim | Type | Evidence Cited | Falsifiable? |
|---|-------|------|---------------|-------------|
| 1 | [Specific claim] | Causal/Predictive/etc. | [What evidence supports it] | Yes/No |
| 2 | [Specific claim] | Causal/Predictive/etc. | [What evidence supports it] | Yes/No |

### Falsification Criteria

| Claim | What Would Disprove It | How to Test | Effort |
|-------|----------------------|-------------|--------|
| #1 | [Specific criterion] | [Concrete test] | Low/Med/High |
| #2 | [Specific criterion] | [Concrete test] | Low/Med/High |

### Evidence Quality

| Claim | Evidence Grade | Key Weakness | GRADE Assessment |
|-------|--------------|--------------|-----------------|
| #1 | A/B/C/D/F | [Primary concern] | [Which of the 9 questions is most concerning] |
| #2 | A/B/C/D/F | [Primary concern] | [Which of the 9 questions is most concerning] |

### Bias Check

| Bias Detected | Where | Impact |
|--------------|-------|--------|
| [Bias name] | Claim #X | [How it affects the conclusion] |

### Competing Explanations

| Evidence | Proposed Explanation | Alternative Explanations |
|----------|---------------------|------------------------|
| [Data point] | [Original claim] | 1. [Alternative] 2. [Alternative] |

### Verdict

**Overall evidence strength:** Strong / Moderate / Weak / Insufficient

**Confidence level:** [X%] — this forces probabilistic rather than binary thinking

**Recommendations:**
1. [Specific action to strengthen the weakest claim]
2. [Specific action to test the riskiest assumption]
3. [What would change this verdict — the Magic Question]
```