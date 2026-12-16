# Change flow (new feature, or change to a module)

Use whenever the user wants to add something, change an existing module or feature, or remove
something, at any point in the project.

## 1. Check the impact on the table

Read `docs/requirements-traceability.md` and work out:
- Is it a **new requirement** (new row), a **change** to an existing one, or a **removal**?
- Which modules does it touch? Does it break or change a requirement marked "Yes"?
- Does it need new security requirements (S#)?

## 2. Show the proposal and ask

Show the user, before changing anything:

1. **Table changes:** the rows to add, change or remove, as a short list, not a table
   (`R7 (new): <requirement> → <module>, <source>`, `R3 (changed): <old> → <new>`).
2. **New issues:** title, size label (`large` 2 h / `medium` 1 h / `small` 30 min), and the
   module's milestone (when milestones are on).
   Include the rework of existing code and its tests, not only the new code.
3. **Duration:** the added time and the new project total:
   `gh issue list --state all --limit 1000 --json number,title,labels,milestone,state | python3 ~/.claude/skills/ssdlc/scripts/estimate.py --add large small`
   (list the size of each new issue after `--add`).

4. **Deployed system:** if the system is live, also show the checks below and add their work
   to the issues.

Ask: "Apply this change to the requirements table and create these issues?"

## 3. Apply after a yes

1. Update the table rows and add a line to its **Change log** (date, change, approved by).
2. Create the issues with `gh issue create` (same format as phase 2), linked to the requirement
   IDs. Put each issue in its module's milestone. A new module gets a new milestone (when
   milestones are on).
3. Fill the **Issues** column, and set "In system" back to "Partial" for any changed
   requirement that was "Yes".
4. Republish the Artifact page, and show the new total duration and the link in chat.

If the user says no, change nothing.

## Deployed system checks

When the change goes into a system that is already live, plan for these. Each item that needs
work becomes part of an issue, so its time is counted:

- **Regression tests first:** before changing existing behavior, write tests that pin down
  what it does today, then change it. Run the whole suite before pushing.
- **Live data:** database migrations must work on existing records, be reversible, and run
  after a backup. Plan how existing data is converted or filled in for new fields.
- **Compatibility:** do not break existing users, API clients, mobile app versions or
  integrations. If something must break, plan a transition (old and new side by side, a
  version, or a notice to the client).
- **Rollout:** test on staging first. Consider a feature flag for risky changes. Agree a deploy
  window with the client if users will notice downtime.
- **Rollback:** how to undo the release, including the migration.
- **Touched old code:** security review the existing files the change touches. Findings in old
  code go to the risk register; fix them in their own issue, not mixed into the change.

## Emergency fixes (hotfix)

When production is broken or under attack and waiting would cause harm (ISO 27001 A 8.32):

1. Ask the user to confirm it is an emergency and who approves the hotfix (can be verbal).
2. Create a sized issue labeled `hotfix` as well as its size. Fix with the smallest safe
   change. Tests and the secret scan still run; the full review can follow after.
3. After the fix is live, within 1 working day: complete phase 5 (Verify) on the change,
   update the traceability table if needed (Change flow), add any remaining risk to
   `docs/risk-register.md`, and record in the PR: what broke, what was changed, who approved
   it, and when.
