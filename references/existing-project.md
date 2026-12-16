# Existing or deployed project

Use when the project already has code (and maybe a live system) but no
`docs/requirements-traceability.md`. Never block a requested change or an urgent fix while
onboarding: the scoped path below lets work start right away.

## 1. Ask which path

> This project has no requirements table yet. How do you want to start?
> 1. **Just this change (recommended when a client request is waiting):** map only the parts
>    of the system the change touches, then plan and build the change.
> 2. **Full onboarding:** map the whole system and run a security baseline first.

Option 1 can grow into option 2 later. Each new change maps a bit more of the system, and the
full onboarding can be done whenever there is time.

## 2. Path A: just this change (scoped)

1. **Get the client's request.** Ask for the document or the typed request, the same as
   phase 1. Number the new requirements as usual (R#), and add your own additional
   requirements too, with source "Developer, <date>".
2. **Map only what the change touches.** Read the code around the request: modules, routes,
   database tables, screens, integrations. Add each existing feature the change touches as a
   row with source `Existing code (<path>)` and In system "Yes". Leave the rest of the system
   out for now.
3. **Write the table** (`docs/requirements-traceability.md`, phase 1 format) with a note under
   the title: `Scope: partial - only modules touched by changes so far`. Show it and ask for
   approval.
4. **Follow the Change flow** ([change-request.md](change-request.md)) for the rest:
   impact, sized issues in the module's milestone, added duration, approval, then build. The
   "Deployed system" checks there apply.
5. **Security:** run the normal verify phase on the change, plus a security review of the
   existing files the change touches (not the whole codebase). Findings in old code go to
   `docs/risk-register.md` with deadlines; do not silently fix unrelated code in the same PR.
6. **Project security:** if `docs/project-security.md` is missing, offer to run Parts A and B
   after this change is delivered, not before.

## 3. Path B: full onboarding

1. **Map what exists.** Read the code, routes, models, README, docs and existing issues. Build
   the requirements table from what the system does: source `Existing code (<path>)`,
   In system Yes or Partial. Show it and ask the user to confirm, because code shows what was
   built, not always what was intended.
2. **Compare with client requirements.** If the original requirements or contract exist, add
   them: requirements never built get "No"; features nobody asked for are listed for the user
   to keep or remove.
3. **Security baseline** (read-only, never changes production):
   - Full security review of the codebase with `owasp-security-check`.
   - Dependency scan, license check, and a secret scan of the whole git history
     (`gitleaks detect` without `--no-git`, if installed). A secret found in history must be
     rotated, not only deleted.
   - Project security checklist Parts A and B right away, since the system is live.
   - `docs/config-baseline.md` from the current production settings the user can share.
   - Every finding goes to `docs/risk-register.md` with a fix deadline by severity.
4. **Bring the issues in line.** Ask the questions about milestones and PR mode. Give existing
   open issues a size label and their module's milestone (ask before editing them on GitHub).
   Baseline fixes become sized issues. Show the time needed to close the gaps.
5. Remove the "Scope: partial" note when the whole system is mapped.
