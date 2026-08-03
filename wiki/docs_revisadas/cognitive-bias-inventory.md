# Cognitive Bias Inventory

## Core Principle

Cognitive biases are not accusations — they are patterns in human reasoning that systematically distort judgment. The Fool's job is to flag when a bias may be influencing a decision, not to shame the user. Frame bias findings as: "This pattern is common in this type of decision, and here's how it might be affecting your reasoning."

## When to Use This File

Read this file on every challenge pass, regardless of mode. After generating your mode-specific challenges, scan the user's reasoning against this inventory. Weave bias findings into your challenges — do not present them as a separate "bias report."

## The Primary Bias Inventory

### Decision-Making Biases

<table>
  <thead>
    <tr>
      <th>Bias</th>
      <th>Description</th>
      <th>Detection Signal</th>
      <th>Debiasing Technique</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Confirmation bias</b></td>
      <td>Seeking evidence that confirms existing belief</td>
      <td>Only positive evidence cited; no counter-evidence considered</td>
      <td>"What evidence would you need to see to change your mind?"</td>
    </tr>
    <tr>
      <td><b>Anchoring</b></td>
      <td>Over-relying on first piece of information</td>
      <td>First estimate unchanged despite new data; round numbers dominate</td>
      <td>"Generate your own estimate BEFORE looking at others"</td>
    </tr>
    <tr>
      <td><b>Sunk cost fallacy</b></td>
      <td>Continuing because of past investment</td>
      <td>"We've already spent 6 months on this" as justification to continue</td>
      <td>"If you were starting fresh today with no prior investment, would you choose this?"</td>
    </tr>
    <tr>
      <td><b>Status quo bias</b></td>
      <td>Preferring current state despite evidence for change</td>
      <td>"It's always been this way" or "changing is risky" without quantifying</td>
      <td>"What is the cost of NOT changing? Is doing nothing really free?"</td>
    </tr>
    <tr>
      <td><b>Overconfidence</b></td>
      <td>Overestimating the accuracy of one's predictions</td>
      <td>Point estimates instead of ranges; no contingency planning</td>
      <td>"Give me a confidence interval: what's the 10th and 90th percentile outcome?"</td>
    </tr>
    <tr>
      <td><b>Planning fallacy</b></td>
      <td>Underestimating time, cost, and risk of future actions</td>
      <td>Best-case estimates presented as likely; no buffer for unknowns</td>
      <td>"What happened the last 3 times you estimated something similar?"</td>
    </tr>
  </tbody>
</table>

### Social and Group Biases

<table>
  <thead>
    <tr>
      <th>Bias</th>
      <th>Description</th>
      <th>Detection Signal</th>
      <th>Debiasing Technique</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Groupthink</b></td>
      <td>Desire for conformity suppresses dissent</td>
      <td>"The whole team agrees" with no documented dissent</td>
      <td>"Was there a moment where someone almost disagreed? What stopped them?"</td>
    </tr>
    <tr>
      <td><b>Authority bias</b></td>
      <td>Deferring to authority regardless of evidence quality</td>
      <td>"The CTO/architect/Google says so" as primary evidence</td>
      <td>"If this proposal came from a junior engineer, would the evidence be sufficient?"</td>
    </tr>
    <tr>
      <td><b>Bandwagon effect</b></td>
      <td>"Everyone is doing it" as justification</td>
      <td>Trend adoption without fitness assessment</td>
      <td>"Is the reason everyone is doing it the same reason you should?"</td>
    </tr>
    <tr>
      <td><b>Survivorship bias</b></td>
      <td>Focusing on successes, ignoring failures</td>
      <td>"All the successful companies do X"</td>
      <td>"How many companies tried X and failed? What happened to them?"</td>
    </tr>
  </tbody>
</table>

### Information Processing Biases

<table>
  <thead>
    <tr>
      <th>Bias</th>
      <th>Description</th>
      <th>Detection Signal</th>
      <th>Debiasing Technique</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Availability heuristic</b></td>
      <td>Overweighting recent or vivid examples</td>
      <td>Decision based on one memorable incident</td>
      <td>"What does the base rate data say? Is this incident representative or exceptional?"</td>
    </tr>
    <tr>
      <td><b>Dunning-Kruger</b></td>
      <td>Overconfidence in unfamiliar domain</td>
      <td>Confident claims about areas outside expertise</td>
      <td>"How much experience does the team have with this specific technology at this scale?"</td>
    </tr>
    <tr>
      <td><b>Framing effect</b></td>
      <td>Decision changes based on how the question is framed</td>
      <td>Positive framing hiding negatives (or vice versa)</td>
      <td>"Reframe: instead of '90% success rate,' say '10% failure rate.' Does that change the decision?"</td>
    </tr>
    <tr>
      <td><b>Recency bias</b></td>
      <td>Overweighting recent events</td>
      <td>Last quarter's incident driving architecture decisions</td>
      <td>"Is this a trend or an outlier? What does the 12-month data show?"</td>
    </tr>
    <tr>
      <td><b>Narrative fallacy</b></td>
      <td>Creating a coherent story from random events</td>
      <td>Clean cause-and-effect narrative with no uncertainty</td>
      <td>"What parts of this story are we connecting retroactively?"</td>
    </tr>
  </tbody>
</table>

## Bias Detection Workflow

For each challenge pass, run this quick scan:

### Step 1: Check the Evidence Chain

- Is evidence selectively presented? → **Confirmation bias**
- Is the first data point dominating the analysis? → **Anchoring**
- Is a single vivid example driving the decision? → **Availability heuristic**
- Is the source of evidence interested in the outcome? → **Authority bias** or **vendor bias**

### Step 2: Check the Decision Frame

- Is past investment being used to justify continuing? → **Sunk cost fallacy**
- Is the status quo being treated as free? → **Status quo bias**
- Are estimates point values instead of ranges? → **Overconfidence**
- Is the timeline based on best-case? → **Planning fallacy**

### Step 3: Check the Social Dynamics

- Did "everyone agree" suspiciously fast? → **Groupthink**
- Is a senior person's opinion treated as evidence? → **Authority bias**
- Is "industry trend" the primary justification? → **Bandwagon effect**
- Are only success stories referenced? → **Survivorship bias**

## Bias Mitigation Techniques Summary

These are the gold-standard debiasing techniques (Fasolo et al. 2025, Nature Scientific Reports 2025):

<table>
  <thead>
    <tr>
      <th>Technique</th>
      <th>What It Does</th>
      <th>When to Apply</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Reference class forecasting</b></td>
      <td>Use historical base rates instead of inside-view estimates</td>
      <td>Any predictive claim or timeline estimate</td>
    </tr>
    <tr>
      <td><b>Pre-mortem</b></td>
      <td>Imagine failure first</td>
      <td>Planning fallacy, overconfidence</td>
    </tr>
    <tr>
      <td><b>Red team / devil's advocate</b></td>
      <td>Structural dissent</td>
      <td>Groupthink, confirmation bias</td>
    </tr>
    <tr>
      <td><b>Blind evaluation</b></td>
      <td>Strip names, titles, vendors from proposals</td>
      <td>Authority bias, halo effect</td>
    </tr>
    <tr>
      <td><b>Probabilistic framing</b></td>
      <td>Force confidence intervals and probability ranges</td>
      <td>Overconfidence, binary thinking</td>
    </tr>
    <tr>
      <td><b>Fresh-start framing</b></td>
      <td>"If starting today with no history, would you choose this?"</td>
      <td>Sunk cost, status quo bias</td>
    </tr>
    <tr>
      <td><b>Inversion</b></td>
      <td>"What would guarantee failure?"</td>
      <td>Confirmation bias, planning fallacy</td>
    </tr>
    <tr>
      <td><b>Seek disconfirming evidence</b></td>
      <td>Actively look for evidence AGAINST your position</td>
      <td>Confirmation bias</td>
    </tr>
    <tr>
      <td><b>The Magic Question</b></td>
      <td>"What would it take to change your mind?"</td>
      <td>All biases — tests commitment to evidence</td>
    </tr>
  </tbody>
</table>

## Integration with Modes

<table>
  <thead>
    <tr>
      <th>Mode</th>
      <th>Most Common Biases to Check</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Socratic Questioning</td>
      <td>Confirmation bias, framing effect, narrative fallacy</td>
    </tr>
    <tr>
      <td>Dialectic Synthesis</td>
      <td>Status quo bias, authority bias, groupthink</td>
    </tr>
    <tr>
      <td>Pre-mortem Analysis</td>
      <td>Planning fallacy, overconfidence, survivorship bias</td>
    </tr>
    <tr>
      <td>Red Team</td>
      <td>Availability heuristic, anchoring, Dunning-Kruger</td>
    </tr>
    <tr>
      <td>Evidence Audit</td>
      <td>Confirmation bias, survivorship bias, authority bias</td>
    </tr>
  </tbody>
</table>

## Anti-Patterns in Bias Communication

<table>
  <thead>
    <tr>
      <th>Anti-Pattern</th>
      <th>Problem</th>
      <th>Better Approach</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>"You have confirmation bias"</td>
      <td>Accusatory, triggers defensiveness</td>
      <td>"I notice the evidence cited is all supportive — what does the counter-evidence look like?"</td>
    </tr>
    <tr>
      <td>Listing 10 biases at once</td>
      <td>Overwhelms, loses impact</td>
      <td>Flag the 1-2 most relevant biases, woven into specific challenges</td>
    </tr>
    <tr>
      <td>Using bias as a trump card</td>
      <td>"You're biased therefore wrong"</td>
      <td>Bias affects the reasoning process, not necessarily the conclusion</td>
    </tr>
    <tr>
      <td>Naming the bias first</td>
      <td>Academic tone alienates</td>
      <td>Describe the pattern, then (optionally) name it</td>
    </tr>
  </tbody>
</table>