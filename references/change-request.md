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
