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
- **Planning:** each module becomes a GitHub milestone (asked once; on by default) holding its
  issues, labeled `small` (30 min),
  `medium` (1 h) or `large` (2 h). The total duration is shown before development starts.
- **Changes:** each new feature or change gets your approval, its own sized issues, and the
  added time.
- **Security in every phase:** quick threat model, secure coding rules, unit tests and
  dependency/secret scans before every push, security code review, and a release checklist.
- **Project security checklist:** `docs/project-security.md` covers repository settings,
  access, secrets, infrastructure, backups, incident response and compliance.
- **Pull requests:** one per issue by default, or one per milestone if you ask.
- **Web view:** the table and plan are published as a private claude.ai artifact page that
  updates with the project.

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
| `references/` | One file per phase, plus the change flow and project security checklist |
| `scripts/estimate.py` | Sums issue sizes into total and remaining duration (`--test` runs its self-check) |
| `scripts/render_view.py` | Builds the requirements and plan web page (`--test` runs its self-check) |

## License

MIT. See [LICENSE](LICENSE).
