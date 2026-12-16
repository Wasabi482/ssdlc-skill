# ISO 27001 evidence map

ISO 27001 certifies the company's information security management system (ISMS), not a single
project. This skill carries out the development controls of Annex A (2022 edition) and keeps
the records an auditor asks for. Copy the map below into the project as
`docs/iso27001-evidence.md` when the user asks for ISO 27001 evidence, or before an audit.

Control numbers follow ISO/IEC 27001:2022 Annex A. Confirm the wording against the company's
copy of the standard and its Statement of Applicability.

## Where the evidence lives

| Control | Topic | Evidence in the project |
|---|---|---|
| 5.8 | Information security in project management | `docs/requirements-traceability.md` (S# requirements), this skill's phases |
| 5.21 | ICT supply chain security | Dependency scans and license checks in PR Security notes; SBOM attached to each release |
| 5.34 | Privacy and protection of PII | Data handling S# requirements in the traceability table |
| 8.4 | Access to source code | `docs/project-security.md` A (repository, people and access) |
| 8.8 | Management of technical vulnerabilities | Scan results in PRs; `docs/risk-register.md` (deadlines, open and closed risks) |
| 8.9 | Configuration management | `docs/config-baseline.md`; changes to it go through PRs |
| 8.10 | Information deletion | Retention and deletion S# requirements, and their tests |
| 8.11 | Data masking | Masking S# requirements, and their tests |
| 8.15 | Logging | Audit trail S# requirement; `docs/project-security.md` B (operations) |
| 8.24 | Use of cryptography | Encryption and key management S# requirements; `docs/config-baseline.md` |
| 8.25 | Secure development life cycle | This skill's process; PR history with Security notes |
| 8.26 | Application security requirements | S# rows in `docs/requirements-traceability.md` |
| 8.27 | Secure system architecture | Threat tables in issue / PR Security notes |
| 8.28 | Secure coding | Build rules; security review results in PR Security notes |
| 8.29 | Security testing in development and acceptance | Unit test results in PRs; release acceptance sign-off in release notes |
| 8.30 | Outsourced development | PR reviews of contractor and AI-generated code (same rules and tests) |
| 8.31 | Separation of development, test and production | `docs/project-security.md` A (secrets) and `docs/config-baseline.md` |
| 8.32 | Change management | Change log in the traceability table; PRs; release approvals; hotfix records |
| 8.33 | Test information | Test data rule in PR Security notes; approvals for any production data use |

## Not covered by this skill (company level)

These are needed for certification and belong to management or the ISMS owner:

- Secure development policy approved by management (this skill's process can be its basis)
- Security awareness and developer training (6.3)
- Incident management process (5.24-5.28)
- Supplier agreements with security clauses (5.19-5.20)
- Risk assessment method, Statement of Applicability, internal audit, management review

## Keeping the evidence

- Evidence lives in git (docs files, PRs, issues, release notes). Do not delete or rewrite it.
  Closed items move to a "Closed" section instead of being removed.
- Ask the user how long records must be kept (company retention policy). Write the answer at
  the top of `docs/iso27001-evidence.md`. If there is no policy, suggest at least 3 years and
  mark it as the user's decision.
