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

## Existing or deployed projects

The skill also works on projects that already have code or are live. When it finds code but no
`docs/requirements-traceability.md`, it asks which path to take:

### 1. Just this change (recommended when a client request is waiting)

For example: the system is deployed, the client asks for a modification, and you have a few
requirements of your own.

1. **Requirements:** the client's request (document or typed) and your own additions, with
   source "Developer, <date>".
2. **Map only what the change touches:** the existing features it affects are added to the
   table with source `Existing code (<path>)` and In system "Yes". The table is marked
   `Scope: partial` and grows with each later change.
3. **Change flow:** impact, sized issues in the module's milestone, added duration, your
   approval, then build.
4. **Deployed system checks**, counted in the issues:
   - Regression tests that pin down today's behavior before it changes
   - Database migrations that work on existing records, can be reversed, and run after a
     backup
   - Compatibility with existing users, API clients, app versions and integrations
   - Staging first, a feature flag for risky changes, a deploy window agreed with the client
   - A rollback plan, including the migration
5. **Security:** the normal checks on the change, plus a review of the old files it touches.
   Problems in old code go to the risk register with their own issue, not mixed into the
   client's change.
6. **Project security checklist:** offered after the change is delivered, not before.

### 2. Full onboarding

Maps the whole system when there is time:

1. Builds the requirements table from the code, routes, models, docs and issues, for you to
   confirm.
2. Compares it with the original client requirements: requirements never built, and features
   nobody asked for.
3. Runs a read-only security baseline: full code review, dependency and license scans, a secret
   scan of the whole git history, the project security checklist, and a configuration baseline
   from production. Every finding goes to the risk register with a deadline.
4. Sizes the existing open issues, puts them in milestones, and shows the time needed to close
   the gaps.

### Still in development

If the project is not deployed yet, the skill asks for your permission to replace its data with
generated test data. Nothing happens without your yes. If you agree, it rewrites seed and fixture files with fake data (every model, edge cases, one user per role),
then resets and reseeds the development database. It checks first that the database is not
production, asks before deleting anything, offers a backup, and runs the tests afterwards. Real
personal data found in the repo goes to the risk register.

Urgent fixes on the live system can use the hotfix path at any time. Onboarding never blocks
them, and it never changes production.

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
