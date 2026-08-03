# Content Quality Assessment

Reference for `sdd-validate`. Absorbed from `documentation-metrics.md` + `qa-docs-coverage` (AI-Agents-public).

## Freshness Scoring

Combine time-based and behaviour-based signals.

### Time-Based Tiers

| Tier | Age | Action |
| :--- | :--- | :--- |
| Fresh | < 90 days | No action |
| Aging | 90-180 days | Review in next cycle |
| Stale | 180-365 days | Flag for rewrite or archive |
| Dead | > 365 days | Archive or delete |

**Verification Script:**
```bash
for f in specs/features/*/spec.md specs/features/*/plan.md specs/features/*/tasks.md; do
  [ -f "$f" ] || continue
  days=$(( ($(date +%s) - $(git log -1 --format=%ct -- "$f" 2>/dev/null || date +%s)) / 86400 ))
  echo "$days days: $f"
done | sort -rn
```

### Behaviour-Based Signals (stronger than timestamps)

- Doc references a dependency version 2+ majors behind
- Documented code path was deleted or renamed
- Related source file changed but doc did not
- Spec mentions a stack that is no longer in `tech.md`

## Metrics Coverage

### Thresholds Green/Yellow/Red

| Metric | Green | Yellow | Red |
| :--- | :--- | :--- | :--- |
| Features with spec.md | 100% | 80-99% | < 80% |
| Specs with plan.md | 100% | 70-99% | < 70% |
| Plans with tasks.md | 100% | 70-99% | < 70% |
| Constitution.md items audited | 100% | — | < 100% |
| Stale pages (>180d) | < 10% | 10-25% | > 25% |

**When to act:**
- Yellow → put on next sprint
- Red → immediate action (block merge of new features until resolved)

## Anti-Patterns for Metrics

- **Vanity metrics:** Counting total specs instead of coverage. More specs is not better.
- **Manual-only audit:** If a metric requires human computation, it won't be computed. Automate or skip.
- **Measure without act:** A dashboard no one looks at is waste. Assign owners to each threshold.
- **Theatrical precision:** Reporting coverage with 2 decimal places when the denominator is an estimate.
- **Ignoring behavior signals:** A spec edited yesterday might be wrong. Combine timestamp with code-change correlation.

## Quality Check by SDD Artifact

### spec.md
- [ ] Clear purpose (the WHAT, not the HOW)
- [ ] BDD scenarios with Given/When/Then
- [ ] Constraints documented
- [ ] `updated` within last 90 days
- [ ] Consistent with `tech.md` (mentioned stack exists?)

### plan.md
- [ ] All 4 canonical sections present
- [ ] ADR with justification + rejected alternative
- [ ] Complete constitution audit
- [ ] Used stack coincides with `tech.md`

### tasks.md
- [ ] Atomic and ordered tasks
- [ ] Each task is verifiable (has done criteria)
- [ ] Consistent with `plan.md` (tasks reflect ADRs?)

## Automation Script

The script `scripts/check-sdd.sh` covers structural validation. For content quality, use:

```bash
# Freshness of specs
find specs/features -name "spec.md" -mtime +90 -exec echo "STALE: {}" \;

# Plans without ADR
grep -L "Decisão:" specs/features/*/plan.md

# Tasks without done verification
grep -L "\[x\]" specs/features/*/tasks.md
```