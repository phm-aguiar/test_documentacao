# Guide to Reasoning Modes

## Signal-to-Mode Mapping

Analyze the user's language and context to identify which mode fits best.

<table>
  <thead>
    <tr>
      <th>User Signal</th>
      <th>Recommended Mode</th>
      <th>Rationale</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>"Is this the right approach?"</td>
      <td>Socratic Questioning</td>
      <td>Exploring assumptions, not yet committed</td>
    </tr>
    <tr>
      <td>"I'm about to commit to X"</td>
      <td>Dialectic Synthesis</td>
      <td>Needs strongest counter-argument before committing</td>
    </tr>
    <tr>
      <td>"What could go wrong?"</td>
      <td>Pre-mortem Analysis</td>
      <td>Explicitly asking about failure modes</td>
    </tr>
    <tr>
      <td>"Is this secure/safe?"</td>
      <td>Red Team</td>
      <td>Security and adversarial framing</td>
    </tr>
    <tr>
      <td>"The data shows that..."</td>
      <td>Evidence Audit</td>
      <td>Claims based on evidence need falsification</td>
    </tr>
    <tr>
      <td>"Everyone agrees that..."</td>
      <td>Socratic Questioning</td>
      <td>Consensus signals unexamined assumptions</td>
    </tr>
    <tr>
      <td>"We chose X over Y"</td>
      <td>Dialectic Synthesis</td>
      <td>Trade-off decision benefits from strongest counter</td>
    </tr>
    <tr>
      <td>"This will definitely work"</td>
      <td>Pre-mortem Analysis</td>
      <td>Overconfidence signals need for failure imagination</td>
    </tr>
    <tr>
      <td>"No one would ever..."</td>
      <td>Red Team</td>
      <td>Assumptions about adversary behavior</td>
    </tr>
    <tr>
      <td>"Studies show..."</td>
      <td>Evidence Audit</td>
      <td>Cited evidence needs quality assessment</td>
    </tr>
    <tr>
      <td>"I have a gut feeling..."</td>
      <td>Evidence Audit</td>
      <td>Intuition needs evidence grounding</td>
    </tr>
    <tr>
      <td>"We've always done it this way"</td>
      <td>Socratic Questioning</td>
      <td>Historical pattern assumed optimal</td>
    </tr>
    <tr>
      <td>"The vendor says..."</td>
      <td>Evidence Audit</td>
      <td>Interested party evidence needs scrutiny</td>
    </tr>
  </tbody>
</table>

## Decision Type Mapping

<table>
  <thead>
    <tr>
      <th>Decision Type</th>
      <th>Primary Mode</th>
      <th>Secondary Mode</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Technology choice</td>
      <td>Dialectic Synthesis</td>
      <td>Pre-mortem Analysis</td>
    </tr>
    <tr>
      <td>Architecture decision</td>
      <td>Pre-mortem Analysis</td>
      <td>Red Team</td>
    </tr>
    <tr>
      <td>Business strategy</td>
      <td>Dialectic Synthesis</td>
      <td>Evidence Audit</td>
    </tr>
    <tr>
      <td>Security design</td>
      <td>Red Team</td>
      <td>Pre-mortem Analysis</td>
    </tr>
    <tr>
      <td>Data-driven conclusion</td>
      <td>Evidence Audit</td>
      <td>Socratic Questioning</td>
    </tr>
    <tr>
      <td>Process/workflow design</td>
      <td>Pre-mortem Analysis</td>
      <td>Socratic Questioning</td>
    </tr>
    <tr>
      <td>Hiring/team decision</td>
      <td>Socratic Questioning</td>
      <td>Dialectic Synthesis</td>
    </tr>
    <tr>
      <td>Vendor selection</td>
      <td>Evidence Audit</td>
      <td>Pre-mortem Analysis</td>
    </tr>
    <tr>
      <td>Trade-off resolution</td>
      <td>Dialectic Synthesis</td>
      <td>Socratic Questioning</td>
    </tr>
    <tr>
      <td>Risk assessment</td>
      <td>Red Team</td>
      <td>Pre-mortem Analysis</td>
    </tr>
    <tr>
      <td>Investment/budget decision</td>
      <td>Evidence Audit</td>
      <td>Dialectic Synthesis</td>
    </tr>
    <tr>
      <td>Product direction</td>
      <td>Socratic Questioning</td>
      <td>Dialectic Synthesis</td>
    </tr>
  </tbody>
</table>

## Domain Mapping

<table>
  <thead>
    <tr>
      <th>Domain</th>
      <th>Default Mode</th>
      <th>Why</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Security</td>
      <td>Red Team</td>
      <td>Adversarial thinking is native to the domain</td>
    </tr>
    <tr>
      <td>Infrastructure</td>
      <td>Pre-mortem Analysis</td>
      <td>Failure modes are the primary concern</td>
    </tr>
    <tr>
      <td>Data/Analytics</td>
      <td>Evidence Audit</td>
      <td>Claims require evidence scrutiny</td>
    </tr>
    <tr>
      <td>Product/UX</td>
      <td>Socratic Questioning</td>
      <td>Assumptions about users need surfacing</td>
    </tr>
    <tr>
      <td>Business</td>
      <td>Dialectic Synthesis</td>
      <td>Strategy benefits from strongest counter</td>
    </tr>
    <tr>
      <td>Architecture</td>
      <td>Pre-mortem Analysis</td>
      <td>Systems fail at integration points</td>
    </tr>
    <tr>
      <td>Legal/Compliance</td>
      <td>Evidence Audit</td>
      <td>Claims must withstand scrutiny</td>
    </tr>
    <tr>
      <td>AI/ML</td>
      <td>Red Team</td>
      <td>Adversarial robustness is critical</td>
    </tr>
    <tr>
      <td>People/Org</td>
      <td>Socratic Questioning</td>
      <td>Hidden assumptions about behavior</td>
    </tr>
  </tbody>
</table>

## Multi-Mode Sequencing

Some situations benefit from running 2 modes in sequence.

### Recommended Sequences

<table>
  <thead>
    <tr>
      <th>Sequence</th>
      <th>When to Use</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Socratic → Dialectic</td>
      <td>User has an untested idea. Surface assumptions first, then argue the counter.</td>
    </tr>
    <tr>
      <td>Pre-mortem → Red Team</td>
      <td>High-stakes system launch. Find internal failures, then external attacks.</td>
    </tr>
    <tr>
      <td>Evidence Audit → Socratic</td>
      <td>Data-driven proposal. Audit the evidence, then question the interpretation.</td>
    </tr>
    <tr>
      <td>Dialectic → Pre-mortem</td>
      <td>Strategic decision. Argue the counter, then stress-test the surviving position.</td>
    </tr>
    <tr>
      <td>Socratic → Evidence Audit</td>
      <td>Proposal with many "obvious" claims. Surface assumptions, then grade the evidence.</td>
    </tr>
  </tbody>
</table>

### When to Suggest Multi-Mode

Recommend a second pass when:

* The first mode reveals a category of risk the user hadn't considered
* The thesis survives the first challenge largely intact (it may need harder testing)
* The domain spans two mapping categories (e.g., a security architecture decision)
* The user's confidence increased after the first pass — a different mode may reveal new angles

### When NOT to Suggest Multi-Mode

* The user's question is narrow and specific
* The first mode already surfaced actionable changes
* The user signals they want to move on
* The synthesis already reached HIGH confidence with clear next steps

## Auto-Recommendation Format

When presenting the recommendation, use this structure:

```
Based on [specific context signal], I recommend **[Mode Name]** because [1-sentence rationale].

[If a secondary mode is relevant:]
After that, a follow-up with **[Secondary Mode]** would [1-sentence benefit].
```

Then confirm with `AskUserQuestion`:

* Option 1: Recommended mode (with "(Recommended)" label)
* Option 2: Secondary mode if applicable
* Option 3: "Let me pick" — return to the full mode selection

## Edge Cases

<table>
  <thead>
    <tr>
      <th>Situation</th>
      <th>Default Mode</th>
      <th>Rationale</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Vague context</td>
      <td>Socratic Questioning</td>
      <td>It surfaces what matters through questions</td>
    </tr>
    <tr>
      <td>Multiple concerns</td>
      <td>Pre-mortem Analysis</td>
      <td>It covers breadth naturally through failure narratives</td>
    </tr>
    <tr>
      <td>User is emotional/frustrated</td>
      <td>Dialectic Synthesis</td>
      <td>Steel manning validates their position before challenging</td>
    </tr>
    <tr>
      <td>Technical vs business split</td>
      <td>Match the mode to which side the user emphasizes</td>
      <td>Follow the energy, address the unspoken second</td>
    </tr>
    <tr>
      <td>User wants to challenge code/PR</td>
      <td>Socratic Questioning</td>
      <td>Read the code first, then probe assumptions behind design choices</td>
    </tr>
    <tr>
      <td>User presents a completed decision</td>
      <td>Evidence Audit</td>
      <td>Auditing evidence is less confrontational for past decisions</td>
    </tr>
    <tr>
      <td>Multi-stakeholder decision</td>
      <td>Dialectic Synthesis</td>
      <td>Different stakeholders embody the thesis and antithesis naturally</td>
    </tr>
  </tbody>
</table>