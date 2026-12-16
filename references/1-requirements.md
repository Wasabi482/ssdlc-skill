# Phase 1: Requirements

Goal: capture what the client needs, turn it into modules, and make sure nothing is missed.

## 1. Get the client requirements

Ask the user first. Do not guess the requirements.

> What does the client need? You can share a requirements document (file path or paste it),
> or just type the requirements here.

- **Document given:** read all of it. Keep each requirement's location (file + section/page)
  for the Source column.
- **Typed in chat:** use them as they are. The source is "Chat, <date>".
- If something is unclear or missing (users and roles, data stored, integrations, platforms),
  ask short questions before moving on.

## 2. Number the requirements

Give each client requirement an ID: R1, R2, R3... Keep the client's own wording. Split a
sentence that holds several needs into separate requirements.

## 3. Find the security requirements

For each requirement, check:
- **Data:** does it touch personal data, passwords, tokens, payments or internal data?
- **Access:** who may use it, and can a user reach another user's data?
- **Abuse:** how could someone misuse it (guessing IDs, brute force, malicious uploads, spam)?
- **Laws and rules:** privacy laws (GDPR or local), payment rules (PCI DSS), company policy.

For any feature that stores personal or sensitive data, also ask (ISO 27001 A 5.34, 8.10,
8.11, 8.15, 8.24):
- **Retention and deletion:** how long is the data kept, and how is it deleted when a user asks
  or the period ends?
- **Masking:** where must data be partly hidden (screens, exports, logs, support tools)?
- **Encryption at rest:** which fields or files must be encrypted in the database or storage?
- **Audit trail:** which actions must be recorded (who, what, when), for example logins,
  permission changes, viewing or exporting personal data, admin actions?
- **Privacy by design:** collect only the data the feature needs.

Add the needed protections as their own requirements with IDs S1, S2... and source
"Security (derived from R#)". Examples: login rate limiting, users can only see their own
records, sensitive fields are not logged.

## 4. Group into modules

Group the requirements into modules (for example: Authentication, User management, Orders,
Reports, Notifications). One module can cover several requirements, and one requirement can
need several modules.

## 5. Write the traceability table

Save it as `docs/requirements-traceability.md` in the project:

```markdown
# Requirements Traceability

Last updated: <YYYY-MM-DD>
PR mode: per issue
Milestones: per module

| ID | Client requirement | Module(s) | Source | In system | Issues |
|----|--------------------|-----------|--------|-----------|--------|
| R1 | Users can register with email and password | Authentication | Client brief.pdf, p.2 §1 | No | |
| S1 | Lock login after 5 failed attempts | Authentication | Security (derived from R1) | No | |

**In system:** No / Partial / Yes

## Change log
| Date | Change | Approved by |
|------|--------|-------------|
| <YYYY-MM-DD> | Initial requirements | <user> |
```

Rules for the table:
- Every requirement has at least one module. A requirement with no module is a gap: say so.
- A module with no requirement is scope creep: ask the user if it should stay.
- Show the table as the Artifact page (see "Showing the table and plan" in SKILL.md), list any
  gaps in chat, and **ask for approval** before moving to phase 2.
