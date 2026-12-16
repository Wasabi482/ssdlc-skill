# SSDLC skill for Claude Code

Takes a project from client requirements to release, with security built into every step. It
keeps every requirement traceable, puts each task on GitHub as an issue with a time estimate,
and shows the total project time before work starts.

## What it does

- **Requirements:** collects the client's requirements (from a document or typed in chat),
  numbers them, adds security requirements, and groups them into modules.
- **Traceability table:** `docs/requirements-traceability.md` in your project maps each
  requirement to its module, its source, whether it is in the system, and its issues. Row
  changes always need your approval.
- **Planning:** each module is broken into GitHub issues labeled `small` (30 min),
  `medium` (1 h) or `large` (2 h), grouped into one milestone per module (see below). The
  total duration is shown before development starts.
- **Changes:** each new feature or change gets your approval, its own sized issues, and the
  added time.
- **Existing or deployed projects:** for a client change on a live system, map only the parts
  the change touches and deliver it right away (with regression tests, safe migrations,
  compatibility, staging and rollback), or onboard the whole system with a security baseline.
- **Security in every phase:** quick threat model, secure coding rules, unit tests and
  dependency/secret scans before every push, security code review, and a release checklist.
- **Project security checklist:** `docs/project-security.md` covers repository settings,
  access, secrets, infrastructure, backups, incident response and compliance.
- **Pull requests:** one per issue by default, or one per milestone (module) if you ask.
- **Risk register:** `docs/risk-register.md` records every finding not fixed right away, with
  fix deadlines by severity (Critical 7 days, High 30, Medium 90) or a named approver.
- **Releases:** security acceptance tests, a rollback plan, and a named sign-off recorded in
  the release notes. Emergency hotfixes have their own fast path, recorded afterwards.
- **Web view:** the table and plan are published as a private claude.ai artifact page that
  updates with the project.

## Milestones per module

By default, every module gets its own GitHub milestone holding all of that module's issues.

- **Asked once:** during planning, Claude asks whether you want milestones. The answer is saved
  in `docs/requirements-traceability.md` as `Milestones: per module` or `Milestones: none`.
- **Named after the module:** for example "Authentication" or "Reports". The milestone
  description gives the build order and the requirements it covers:
  `Build order: 1 · Covers R1, R2, S1`.
- **Progress per module:** GitHub's milestone page shows how many issues of each module are
  done, and the time estimates are totalled per module.
- **Changes:** new issues for a feature or change go into their module's milestone. A new
  module gets a new milestone.
- **Project security:** work from the project security checklist goes into its own
  "Project security" milestone.
- **Without milestones:** issues are still grouped by module through the `[Module]` prefix in
  their titles, for example `[Authentication] Registration endpoint`.

Modules are built in dependency order: foundations such as setup, database and authentication
first, then core features, then the rest.

## ISO 27001

The skill carries out the development controls of ISO/IEC 27001:2022 Annex A (mainly 8.25-8.33,
plus 5.8, 5.21, 5.34, 8.4, 8.8-8.11, 8.15 and 8.24) and keeps the records an auditor asks for:

- Data handling questions in requirements: retention and deletion, masking, encryption at
  rest, audit trail, privacy by design
- No real production data in tests
- Same review and tests for contractor and AI-generated code; license checks and an SBOM per
  release
- Configuration baseline per environment (`docs/config-baseline.md`)
- Risk register with fix deadlines
- Release sign-off, rollback plan and hotfix records
- An evidence map from each control to the project file that proves it
  (`references/iso27001-evidence.md`)

ISO 27001 certifies a company's information security management system, not a project. This
skill does not make you compliant on its own: the company still needs its policy, training,
incident management, supplier agreements, risk assessment and audits.

## Install

```bash
git clone https://github.com/Wasabi482/ssdlc-skill.git ~/.claude/skills/ssdlc
```

Restart Claude Code. The skill starts when you begin development work, or type `/ssdlc`.

## Requirements

- Claude Code
- `gh` (GitHub CLI), logged in
- Python 3
- Optional: the `owasp-security-check` skill for security code review

## Files

| Path | Purpose |
|---|---|
| `SKILL.md` | Main instructions: phases, session start, rules |
| `references/` | One file per phase, plus existing project onboarding, the change flow, project security checklist, risk register and ISO 27001 evidence map |
| `scripts/estimate.py` | Sums issue sizes into total and remaining duration (`--test` runs its self-check) |
| `scripts/render_view.py` | Builds the requirements and plan web page (`--test` runs its self-check) |

## License

MIT. See [LICENSE](LICENSE).
