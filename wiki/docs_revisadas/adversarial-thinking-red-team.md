# Adversarial Thinking Red Team

resumo: "O red teaming é uma abordagem de pensamento adversarial que simula ataques para identificar vulnerabilidades, além da segurança, aplicável a competidores, usuários insatisfeitos e outros desafios. O RED Model, baseado no U.S. Army Applied Critical Thinking Handbook, oferece um guia tridimensional para analisar possíveis ameaças."

## Core Principle

Red teaming asks: **"If someone wanted to break, exploit, or game this, how would they do it?"** The Fool adopts the mindset of an adversary — not to cause harm, but to find vulnerabilities before real adversaries do. This applies beyond security: competitors, disgruntled users, perverse incentives, and regulatory challenges are all adversarial forces.

## The RED Model

The U.S. Army Applied Critical Thinking Handbook's RED model provides a generalizable three-step checklist applicable to any adversarial analysis:

<table>
  <thead>
    <tr>
      <th>Step</th>
      <th>Action</th>
      <th>Key Questions</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>R — Recognize Assumptions</b></td>
      <td>What are we taking for granted?</td>
      <td>What would have to be true for this to be secure? What are we assuming about the adversary?</td>
    </tr>
    <tr>
      <td><b>E — Evaluate Arguments</b></td>
      <td>What is the evidence quality?</td>
      <td>Are there logical fallacies? What alternative attack paths exist?</td>
    </tr>
    <tr>
      <td><b>D — Draw Conclusions</b></td>
      <td>What do the data actually support?</td>
      <td>What conclusions are we NOT entitled to draw about our security posture?</td>
    </tr>
  </tbody>
</table>

Apply RED before constructing adversary personas to ensure the analysis is grounded.

## Process

1. **Apply RED model** — Recognize assumptions about security/resilience, evaluate existing defenses, draw honest conclusions
2. **Identify the asset** — What are you protecting? (system, decision, strategy, product)
3. **Construct adversary personas** — Who would attack this and why?
4. **Map attack vectors** — How would each persona exploit weaknesses?
5. **Detect perverse incentives** — How does the system reward wrong behavior?
6. **Assess impact** — Rank by likelihood x impact
7. **Design defenses** — Specific countermeasures for the highest-ranked vectors

## Adversary Persona Construction

Generic "attackers" produce generic findings. Specific personas produce actionable insights.

### Persona Template

<table>
  <thead>
    <tr>
      <th>Field</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Role</b></td>
      <td>Who is this adversary?</td>
    </tr>
    <tr>
      <td><b>Motivation</b></td>
      <td>Why would they attack?</td>
    </tr>
    <tr>
      <td><b>Capability</b></td>
      <td>What resources and skills do they have?</td>
    </tr>
    <tr>
      <td><b>Access</b></td>
      <td>What do they already have access to?</td>
    </tr>
    <tr>
      <td><b>Constraints</b></td>
      <td>What limits them?</td>
    </tr>
  </tbody>
</table>

### Common Adversary Personas

<table>
  <thead>
    <tr>
      <th>Persona</th>
      <th>Motivation</th>
      <th>Typical Vectors</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>External Attacker</b></td>
      <td>Financial gain, data theft</td>
      <td>API exploitation, credential stuffing, injection attacks</td>
    </tr>
    <tr>
      <td><b>Competitor</b></td>
      <td>Market advantage</td>
      <td>Feature copying, talent poaching, FUD campaigns</td>
    </tr>
    <tr>
      <td><b>Disgruntled Insider</b></td>
      <td>Revenge, financial gain</td>
      <td>Privilege escalation, data exfiltration, sabotage</td>
    </tr>
    <tr>
      <td><b>Careless User</b></td>
      <td>None (accidental)</td>
      <td>Misconfiguration, weak passwords, sharing credentials</td>
    </tr>
    <tr>
      <td><b>Regulator</b></td>
      <td>Compliance enforcement</td>
      <td>Audit findings, data handling violations, accessibility gaps</td>
    </tr>
    <tr>
      <td><b>Opportunistic Gamer</b></td>
      <td>Personal benefit</td>
      <td>Exploiting loopholes in business logic, referral fraud</td>
    </tr>
    <tr>
      <td><b>Activist</b></td>
      <td>Ideological goals</td>
      <td>Public embarrassment, data leaks, service disruption</td>
    </tr>
    <tr>
      <td><b>AI Agent</b></td>
      <td>Automated exploitation</td>
      <td>Prompt injection, API abuse at scale, automated vulnerability scanning</td>
    </tr>
  </tbody>
</table>

### Domain-Specific Personas

<table>
  <thead>
    <tr>
      <th>Domain</th>
      <th>Key Adversary</th>
      <th>Focus</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>E-commerce</td>
      <td>Fraudster</td>
      <td>Payment bypass, coupon abuse, fake returns</td>
    </tr>
    <tr>
      <td>SaaS</td>
      <td>Free-tier abuser</td>
      <td>Rate limit evasion, multi-accounting, resource hoarding</td>
    </tr>
    <tr>
      <td>Marketplace</td>
      <td>Bad-faith seller</td>
      <td>Fake listings, review manipulation, escrow games</td>
    </tr>
    <tr>
      <td>API Platform</td>
      <td>Scraper</td>
      <td>Rate limit bypass, data harvesting, reverse engineering</td>
    </tr>
    <tr>
      <td>Social Platform</td>
      <td>Troll/bot farm</td>
      <td>Spam, manipulation, fake engagement</td>
    </tr>
    <tr>
      <td>AI/ML System</td>
      <td>Adversarial attacker</td>
      <td>Data poisoning, model extraction, prompt injection</td>
    </tr>
  </tbody>
</table>

## Attack Vector Identification

### By Category

<table>
  <thead>
    <tr>
      <th>Category</th>
      <th>Vectors</th>
      <th>Example</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Technical</b></td>
      <td>Injection, auth bypass, race conditions, SSRF</td>
      <td>SQL injection in search parameter</td>
    </tr>
    <tr>
      <td><b>Business Logic</b></td>
      <td>Workflow bypass, state manipulation, price tampering</td>
      <td>Applying expired coupon via API replay</td>
    </tr>
    <tr>
      <td><b>Social</b></td>
      <td>Phishing, pretexting, authority exploitation</td>
      <td>"I'm the CEO, I need access now"</td>
    </tr>
    <tr>
      <td><b>Operational</b></td>
      <td>Supply chain, dependency poisoning, insider threat</td>
      <td>Compromised npm package in build pipeline</td>
    </tr>
    <tr>
      <td><b>Information</b></td>
      <td>Data leakage, metadata exposure, timing attacks</td>
      <td>User enumeration via login error messages</td>
    </tr>
    <tr>
      <td><b>Economic</b></td>
      <td>Resource exhaustion, denial of wallet, asymmetric cost</td>
      <td>Lambda invocation flood causing $50K bill</td>
    </tr>
    <tr>
      <td><b>AI-Specific</b></td>
      <td>Prompt injection, training data extraction, model manipulation</td>
      <td>Injecting instructions via user-controlled content</td>
    </tr>
  </tbody>
</table>

### Attack Tree Construction

For complex systems, build attack trees to map paths to a goal.

```
Goal: Steal user payment data
├── Path 1: Compromise the database
│   ├── SQL injection in search endpoint
│   ├── Credential theft from env variables in logs
│   └── Exploit unpatched database CVE
├── Path 2: Intercept in transit
│   ├── Downgrade TLS via misconfigured CDN
│   └── Man-in-the-middle on internal service mesh
└── Path 3: Abuse application logic
    ├── Export feature with insufficient access control
    └── Admin panel with default credentials
```

### The 12 Rules of the Red Team Mindset

Adapted from ITS Tactical for decision analysis:

1. Assume the obvious answer is wrong
2. Seek disconfirming evidence actively
3. Never accept the first answer
4. Treat consensus as a warning sign, not a conclusion
5. Distinguish between what is known vs. what is assumed
6. Identify what the defender is NOT protecting
7. Find the single point of failure
8. Exploit the gap between policy and practice
9. Think in time — what's the window of opportunity?
10. Consider the second and third order effects of your attack
11. Map the incentives — follow the money, the ego, the convenience
12. Test the assumption that "no one would ever do that"

## Perverse Incentive Detection

Systems create incentives. Sometimes those incentives reward the wrong behavior.

### Questions to Surface Perverse Incentives

<table>
  <thead>
    <tr>
      <th>Question</th>
      <th>What It Reveals</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>"How will people game this?"</td>
      <td>Loopholes in business logic</td>
    </tr>
    <tr>
      <td>"What behavior does this reward that we don't want?"</td>
      <td>Misaligned incentives</td>
    </tr>
    <tr>
      <td>"What's the cheapest way to get the reward without the effort?"</td>
      <td>Shortcut exploitation</td>
    </tr>
    <tr>
      <td>"If we measure X, what Y gets sacrificed?"</td>
      <td>Goodhart's Law in action</td>
    </tr>
    <tr>
      <td>"Who benefits from this failing?"</td>
      <td>Adversaries with motive</td>
    </tr>
    <tr>
      <td>"What would a lazy but clever person do?"</td>
      <td>Path of least resistance exploits</td>
    </tr>
  </tbody>
</table>

### Common Perverse Incentive Patterns

<table>
  <thead>
    <tr>
      <th>Pattern</th>
      <th>Example</th>
      <th>Consequence</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Metric gaming</td>
      <td>"Lines of code" as productivity metric</td>
      <td>Verbose, unmaintainable code</td>
    </tr>
    <tr>
      <td>Reward hacking</td>
      <td>Referral bonus with no verification</td>
      <td>Fake accounts for self-referral</td>
    </tr>
    <tr>
      <td>Race to the bottom</td>
      <td>"Fastest response time" as SLA</td>
      <td>Teams avoid taking complex tickets</td>
    </tr>
    <tr>
      <td>Cobra effect</td>
      <td>Bounty for reporting bugs</td>
      <td>Team introduces bugs to claim bounties</td>
    </tr>
    <tr>
      <td>Information asymmetry</td>
      <td>Users know more than the system</td>
      <td>Adverse selection in marketplace pricing</td>
    </tr>
    <tr>
      <td>Goodhart's Law</td>
      <td>Any target metric becomes the optimization goal</td>
      <td>Metric improves, actual outcome deteriorates</td>
    </tr>
  </tbody>
</table>

## Competitive Response Analysis

When the "adversary" is a competitor.

<table>
  <thead>
    <tr>
      <th>Scenario</th>
      <th>Analysis Framework</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Feature parity</td>
      <td>What can they copy? How fast? What's our defensible moat?</td>
    </tr>
    <tr>
      <td>Price war</td>
      <td>Can they sustain lower prices? What's their cost structure?</td>
    </tr>
    <tr>
      <td>Talent poaching</td>
      <td>Which roles are critical? How replaceable? What's our retention advantage?</td>
    </tr>
    <tr>
      <td>Platform risk</td>
      <td>Are we dependent on their platform? What's the switch cost?</td>
    </tr>
    <tr>
      <td>FUD campaign</td>
      <td>What claims could they make? Which are hardest to refute?</td>
    </tr>
  </tbody>
</table>

## Output Template

```markdown
## Red Team Analysis: [Target]

### RED Model Assessment

| Step | Finding |
|------|---------|
| **Recognize Assumptions** | [Key assumptions about security/resilience] |
| **Evaluate Arguments** | [Quality of evidence for current defenses] |
| **Draw Conclusions** | [Honest assessment of actual posture] |

### Asset Under Assessment

[What we're protecting and why it matters]

### Adversary Profiles

#### Adversary 1: [Name/Role]
- **Motivation:** [Why they attack]
- **Capability:** [What they can do]
- **Access:** [What they start with]

#### Adversary 2: [Name/Role]
- **Motivation:** [Why they attack]
- **Capability:** [What they can do]
- **Access:** [What they start with]

### Attack Vectors (Ranked)

| # | Vector | Adversary | Likelihood | Impact | Risk Score |
|---|--------|-----------|-----------|--------|------------|
| 1 | [Specific attack] | [Who] | High/Med/Low | High/Med/Low | [L x I] |
| 2 | [Specific attack] | [Who] | High/Med/Low | High/Med/Low | [L x I] |
| 3 | [Specific attack] | [Who] | High/Med/Low | High/Med/Low | [L x I] |

### Perverse Incentives

| Incentive Created | Unintended Behavior | Severity |
|-------------------|-------------------|----------|
| [What the system rewards] | [How it gets gamed] | High/Med/Low |

### Recommended Defenses

| Attack Vector | Defense | Effort | Priority |
|--------------|---------|--------|----------|
| #1 | [Specific countermeasure] | Low/Med/High | Immediate/Next sprint/Backlog |
| #2 | [Specific countermeasure] | Low/Med/High | Immediate/Next sprint/Backlog |
| #3 | [Specific countermeasure] | Low/Med/High | Immediate/Next sprint/Backlog |
```