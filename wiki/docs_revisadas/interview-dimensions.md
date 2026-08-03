# Interview Dimensions

This document defines the dimensions that the `sdd-brainstorm` skill must cover during the interview with `AskUserQuestion`. Each dimension has base questions, follow-up tips, and "ready" criteria to know when to advance.

## General Rules

- **Order:** Follow the order below, but be flexible — if the user has already answered a dimension before you ask, mark it as covered and skip it.
- **One question per `AskUserQuestion`:** never stack dimensions in the same call.
- **Multiple choice whenever possible:** transform open-ended questions into options when it makes sense.
- **Ready criteria:** each dimension lists what constitutes "enough input".

## 2. Scope (Scope)

**What to discover:** What goes in and what explicitly does NOT go in this feature.

**Base Questions:**
- "What should this feature DO? List the 2-3 main behaviors."
- "What definitely does NOT part of this feature? (let's make it explicit)"

**Follow-ups if vague:**
- "That you mentioned — is core or nice-to-have?"
- "If had to cut something for deadline, what would go first?"

**Ready when:** Has a list of "in" with 2-5 items and a list of "out" with at least one item explicit.


## 4. Alternative Scenarios and Edge Cases

**What to discover:** What can go wrong? How does the system react?

**Base Questions:**
- "What happens if [invalid input / network failure / missing data]?"
- "Is there a concurrency scenario? (two users at the same time)"
- "What happens if external service X is down?"

**Follow-ups if vague:**
- "Have you seen this problem happen in a similar feature?"
- "What's the worst case possible here?"

**Ready when:** At least 2 edge cases identified with expected behavior defined for each one.


## 6. Success Criteria (Success Criteria)

**What to discover:** How do we know that the feature is ready and working?

**Base Questions:**
- "How do we know this feature is done? What defines 'done'?"
- "Is there a success metric? (e.g., 'reduce time of X by 50%', '0 errors in log')"

**Follow-ups if vague:**
- "If were to test manually, what would you check?"
- "Is there any benchmark or baseline current to compare?"

**Ready when:** At least 2 measurable criteria (checklist style).
If the user doesn't know, suggest standard criteria: "tests pass",
"main scenario works end-to-end".


## Shortcuts and Flexibility

- **"I don't know"**: The user does not know how to answer. Offer suggestions based on common practices and ask them to choose or refine.
- **"Trust you"**: Fill the dimension with reasonable defaults and present it for validation in the spec draft.
- **"Skip this"**: Skip the dimension and register "Not specified" in the spec. Only skip if the user insists.
- **User already covered the dimension before you ask:** Mark as covered and advance. Don't repeat.