# Phase 2: Planning

Goal: turn the modules into phases and sized GitHub issues, and show the user the total
duration before any development starts.

## 1. Break modules into phases

Order by dependency: foundations first (project setup, database, authentication), then core
features, then secondary features, then hardening and release. Each phase becomes a GitHub
**milestone**, for example "Phase 1: Foundation".

## 2. Break phases into issues

Each issue is one task that can be done and checked on its own. Size it:

| Label | Time | Typical work |
|---|---|---|
| `large` | 2 h | A full endpoint with validation and tests, a complete screen, a module integration |
| `medium` | 1 h | A form, a simple endpoint, a database migration with its model |
| `small` | 30 min | A config change, a small UI fix, one validation rule |

- Anything bigger than 2 h is split into several issues.
- Include the work people forget: project setup, tests, security requirements (S#),
  deployment, documentation.

Issue title: `[Module] Short task`. Body:

```markdown
**Requirement(s):** R3, S1
**Module:** Authentication
**Task:** <what to build>
**Acceptance criteria:**
- [ ] <checkable result>
**Security notes:** <relevant S# requirements or threats, or "none">
```

## 3. Show the plan and ask before creating anything

Before touching GitHub:

1. Write the planned issues to `<scratchpad>/issues.json`, each item as
   `{"title": ..., "labels": [{"name": "large"}], "milestone": {"title": "Phase 1: Foundation"}, "state": "OPEN"}`.
2. Render and publish the Artifact page with these planned issues (see "Showing the table and
   plan" in SKILL.md). It shows the duration per phase and the total.
3. In chat, list the phases with their issue titles and sizes (one line each), and the total
   duration from `python3 ~/.claude/skills/ssdlc/scripts/estimate.py < <scratchpad>/issues.json`.

Ask: "Create these <n> issues on GitHub?" Only continue after a yes.

## 4. Create on GitHub

Check `gh auth status` and that the project has a GitHub remote. If not, ask the user how to
proceed (create the repo, or keep the plan in `docs/project-plan.md` for now).

```bash
gh label create large  --color d73a4a --description "~2 hours"  --force
gh label create medium --color fbca04 --description "~1 hour"   --force
gh label create small  --color 0e8a16 --description "~30 minutes" --force
gh api repos/{owner}/{repo}/milestones -f title="Phase 1: Foundation"
gh issue create --title "[Auth] Registration endpoint" --label large \
  --milestone "Phase 1: Foundation" --body-file <file>
```

Then fill the **Issues** column of the traceability table with the issue numbers.

## 5. Show the total from GitHub

```bash
gh issue list --state all --limit 1000 --json number,title,labels,milestone,state \
  | python3 ~/.claude/skills/ssdlc/scripts/estimate.py
```

The script shows each phase, the total duration and the remaining (open) duration, converted to
years, months, weeks, days, hours and minutes. It uses a work calendar: 1 day = 8 h,
1 week = 5 days, 1 month = 4 weeks, 1 year = 12 months. It also lists issues with no size label;
fix those.

## 6. Next: project security setup

Once the issues exist, run Part A of the project security checklist
([0-project-security.md](0-project-security.md)) before building the first issue.
