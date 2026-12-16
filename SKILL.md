---
name: ssdlc
description: Full Secure Software Development Life Cycle (SSDLC) for a project, from client requirements to release. Use at the START of any development work - a new project, a new feature, a change to an existing module, or resuming work on a project that has docs/requirements-traceability.md. Also use when the user shares client requirements or a requirements document, asks to plan, estimate, or "how long will this take", wants GitHub issues created, asks to add or change a feature/module, says ready for PR/merge/release, or mentions "ssdlc", "SDLC", "traceability", "requirements" or "threat model".
---

# SSDLC

The whole development process, from nothing to finished, with a security step in every phase.
It keeps two things true at all times:

1. **Every client requirement is covered** - the traceability table maps each requirement to a
   module, its source, and whether it is in the system.
2. **The user knows how long it takes** - every piece of work is a sized GitHub issue, and the
   total duration is shown before development starts and after every change.

## Phases

| Phase | When | Load |
|---|---|---|
| 1. Requirements | New project or no traceability table yet | [references/1-requirements.md](references/1-requirements.md) |
| 2. Planning | After the table is approved | [references/2-planning.md](references/2-planning.md) |
| Project security | Part A after the plan is approved; Part B before the first release; Part C ongoing | [references/0-project-security.md](references/0-project-security.md) |
| 3. Design | Before building a module or API | [references/3-design.md](references/3-design.md) |
| 4. Build | Working on an issue | [references/4-build.md](references/4-build.md) |
| 5. Verify | Ready for PR / merge | [references/5-verify.md](references/5-verify.md) |
| 6. Release | Ready to release / deploy | [references/6-release.md](references/6-release.md) |
| Change | New feature, or a change to an existing module, at any time; includes emergency hotfixes | [references/change-request.md](references/change-request.md) |
| Existing project | Code exists but there is no traceability table | [references/existing-project.md](references/existing-project.md) |
| Risk register | A finding or risk is not fixed right away | [references/risk-register.md](references/risk-register.md) |
| ISO 27001 evidence | The user mentions ISO 27001, an audit, or asks where the evidence is | [references/iso27001-evidence.md](references/iso27001-evidence.md) |

## Start of every development session

1. Look for `docs/requirements-traceability.md` in the project.
   - **Missing, new project (no code yet):** start at phase 1. Do not write code before the
     table and plan are approved.
   - **Missing, existing or deployed project (code already there):** follow
     [references/existing-project.md](references/existing-project.md). It asks whether to
     handle just the requested change or onboard the whole system. Never block a client change
     or an urgent fix on full onboarding. If the project is still in development (not
     deployed), ask the user for permission to regenerate its seed, fixture and development
     database data with generated test data, as described there. Never do it without a yes.
   - **Present:** read it. Show a short status (how many requirements are Yes / Partial / No)
     and the remaining duration (run the estimate script, see phase 2).
   - If `docs/risk-register.md` exists, mention in one line any finding past its fix deadline
     and any accepted risk due for review.
   - If the plan is approved but `docs/project-security.md` is missing, run Part A of the
     project security checklist before building. If it exists, mention any overdue Part C task
     in one line.
2. Work out what the user wants to do now and load that phase's file.
3. If the request adds, changes or removes anything in the table, follow the **Change** flow
   first. Never change the table's rows without asking the user.

## Showing the table and plan

Wide tables get cut off in the terminal, so **never print the full table or plan in chat**.
Show them as an Artifact page instead. `docs/requirements-traceability.md` stays the source of
truth; the page is a view generated from it.

1. Get the issues as JSON: `gh issue list --state all --limit 1000 --json number,title,labels,milestone,state > <scratchpad>/issues.json`
   (before issues exist, write the planned issues in the same format).
2. Render the page:
   `python3 ~/.claude/skills/ssdlc/scripts/render_view.py docs/requirements-traceability.md <scratchpad>/ssdlc-view.html --issues <scratchpad>/issues.json --title "<project name>"`
3. Publish it with the Artifact tool (icon `checklist`).
   - First time: save the link in the traceability file as a `View: <url>` line under
     "PR mode".
   - Later, including in new sessions: read the `View:` link, then publish to that `url` so the
     link stays the same.
4. In chat, show only: the counts (Yes / Partial / No), total and remaining duration, the link,
   and the rows that changed, as a short list (`R7 (new): <requirement> → <module>, <source>`).
5. Republish the page every time the table or the issues change.

If the Artifact tool is not available, give the path of the rendered HTML file to open in a
browser, and the traceability file's GitHub link.

## Hard rules

- **Ask before changing the table.** Adding, changing or removing a requirement or module
  always needs the user's approval. Only the "In system" and "Issues" columns may be updated
  without asking, after work is verified, and the update is mentioned in the reply.
- **Nothing gets built without an issue.** Every task, including changes and fixes, is a GitHub
  issue labeled `large` (2 h), `medium` (1 h) or `small` (30 min). Work bigger than 2 h is split.
- **Show the plan and durations before starting**, and ask before creating issues on GitHub.
- **Unit tests pass before every push.** Write tests while building, and run the full suite
  before pushing. Never push with failing tests.
- **One milestone per module by default.** Ask once whether to use milestones; save the
  answer as the "Milestones" line in the traceability table.
- **One PR per issue by default.** Use one PR per milestone only when the user asks for it.
  The choice is saved as the "PR mode" line in the traceability table.
- **Totals come from the script**, not mental math:
  `~/.claude/skills/ssdlc/scripts/estimate.py` (see phase 2).
- **No real production data in tests**, fixtures or development databases.
- **No silent risk acceptance.** Every unfixed finding goes to `docs/risk-register.md` with a
  deadline or a named approver. Claude never accepts a risk or records an approval itself.
- **Releases are signed off** by a named person, with a rollback plan, recorded in the
  release notes.
- For security code review, use the `owasp-security-check` skill.
- SSDLC covers the code. Security for the rest of the project (repository, access, secrets,
  infrastructure, operations, compliance) is in the project security checklist. Never claim
  the project is fully secure or ISO 27001 compliant; say what was checked. Certification is
  for the company's ISMS, not for a project.
