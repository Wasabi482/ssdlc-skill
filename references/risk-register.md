# Risk register and vulnerability deadlines

ISO 27001 clause 6.1.3 / 8.3 (risk treatment) and Annex A 8.8 (technical vulnerabilities).

Every security risk the team decides **not** to fix right away is recorded here, with an owner
and a review date. A risk is never accepted silently in a chat or a PR comment.

## When to add an entry

- A Critical or High finding is not fixed before merge or release (phase 5 or 6).
- A threat from the design phase is accepted instead of mitigated.
- A project security checklist item stays Fail on purpose.
- A dependency has a known vulnerability with no fix available yet.

Ask the user before adding the entry: "Accept this risk? Who approves it, and until when?"
Only the user (or the person they name) can accept a risk. Claude never accepts one.

## Fix deadlines by severity

Unless the project sets its own (edit the table in `docs/risk-register.md`), use these:

| Severity | Fix within | Examples |
|---|---|---|
| Critical | 7 days | Remote code execution, auth bypass, exposed secrets, SQL injection on live data |
| High | 30 days | User A can read user B's data, stored XSS, vulnerable dependency with a known exploit |
| Medium | 90 days | Missing security headers, weak rate limits, verbose errors |
| Low | Next planned update | Minor hardening |

A finding past its deadline is flagged at the start of every session until it is fixed or
formally accepted in the register.

## Template: `docs/risk-register.md`

```markdown
# Risk Register

Last reviewed: <YYYY-MM-DD>

## Fix deadlines
| Severity | Fix within |
|---|---|
| Critical | 7 days |
| High | 30 days |
| Medium | 90 days |
| Low | Next planned update |

## Open risks
| ID | Risk | Severity | Found (date, where) | Decision | Reason | Approved by | Review / fix by | Issue | Status |
|----|------|----------|---------------------|----------|--------|-------------|-----------------|-------|--------|
| K1 | Login has no rate limit | High | 2026-12-16, PR #12 | Fix later | Launch date fixed by client | Project lead | 2027-01-15 | #31 | Open |

**Decision:** Fix now / Fix later (has a deadline) / Accept (has a review date) / Transfer (e.g. insurance, supplier)
**Status:** Open / Fixed / Accepted / Closed

## Closed risks
(move rows here when fixed or closed, keep them as evidence)
```

## Rules
- Every "Fix later" entry has a sized GitHub issue and a fix-by date within its deadline.
- Every "Accept" entry has a review date, at most 12 months away.
- Do not delete rows. Move them to "Closed risks", so the history stays as audit evidence.
