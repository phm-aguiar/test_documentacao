```markdown
## Pre-Mortem: Migration Plan

**Timeframe:** 6 months from now

### Failure Narratives

#### 1. Database Connection Pool Exhaustion — Likelihood: High | Impact: High

It's 6 months from now. During the database migration from PostgreSQL to the new schema, a batch job silently drops records where the `legacy_id` field contains special characters (~2% of records). The team discovers the problem 2 weeks post-migration when a customer reports missing order history. By then, the legacy database has been decommissioned and backups have rotated past the migration date. The root cause was that the migration script was tested against a sanitized staging dataset that didn't include special characters.

#### 2. Overlap Period with Legacy System — Likelihood: Medium | Impact: High

It's 6 months from now. During the database migration, there is an overlap period where both the old and new systems are running simultaneously. The team discovers this issue when a critical service fails due to a conflict between the two systems. By then, the legacy system has been decommissioned but the overlapping services have not yet been fully integrated. This leads to cascading failures across dependent services.

#### 3. Budget Overrun — Likelihood: Low | Impact: High

It's 6 months from now. The migration budget is overrun due to unforeseen complexities and additional requirements that were not accounted for during planning. By then, the project has already started but significant resources have been committed without proper contingency plans in place. This leads to a critical situation where the team must either cut costs or delay the project, potentially causing further delays and financial losses.

### Early Warning Signs

| Signal | Failure It Predicts | Check Frequency |
|--------|-------------------|-----------------|
| "We'll figure that out later" repeated 3+ times | Critical decisions being deferred, not resolved | Every planning session |
| No one can explain the rollback plan | Rollback hasn't been designed | Before launch |
| Estimates keep growing | Hidden complexity being discovered incrementally | Weekly |
| Key meetings kept getting rescheduled | Stakeholder alignment is weaker than assumed | Weekly |
| "It works locally" | Environment parity is worse than assumed | Every sprint |
| Testing phase compressed | Quality will be sacrificed | Mid-project checkpoint |
| No metrics defined for success | No one will know if this worked | Before kickoff |

### Mitigations

| Failure | Mitigation | Effort | Reduces Risk By |
|---------|-----------|--------|-----------------|
| Database Connection Pool Exhaustion | Implement stricter validation checks on `legacy_id` field before dropping records. | Low | 50% |
| Overlap Period with Legacy System | Develop a detailed rollback plan and conduct thorough testing to ensure compatibility between the old and new systems. | Medium | 70% |
| Budget Overrun | Conduct a comprehensive risk assessment and identify potential cost-saving measures or alternative solutions. | High | 80% |

### Inversion Check

**What would guarantee failure:**
1. The migration script was tested against a sanitized staging dataset that didn't include special characters.
2. No rollback plan is designed before the migration starts.
3. Estimates keep growing due to hidden complexities.

**Do any exist now?** [Yes/No with specifics for each]
```

This output template includes all the required sections and examples, ensuring clarity and consistency in the documentation.