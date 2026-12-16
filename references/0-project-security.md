# Project security (beyond the code)

SSDLC covers the code. This checklist covers the rest of the project: the repository, access,
secrets, infrastructure, operations, third parties and compliance. It runs at two points:

- **Part A: before the first issue is built** (right after the plan is approved).
- **Part B: before the first release to production** (together with phase 6).
- **Part C: ongoing**, shown at the start of a session when an item is due.

## How to run it

1. Create or open `docs/project-security.md` in the project (template below).
2. Check every item Claude can check itself (commands below). Ask the user about the rest.
   Use one short question per group, not one per item.
3. Mark each item:
   - **Pass:** done.
   - **Fail:** not done. Say what to do.
   - **N/A:** does not apply, with the reason.
   - **Unknown:** the user doesn't know yet. Name who should find out.
   Give every item an owner (a role or a name).
4. A Fail item that needs work becomes a sized GitHub issue (`small` / `medium` / `large`) in a
   "Project security" milestone (treated as its own module, `[Project security]`). Show the added time, and ask before creating the
   issues, the same as the Change flow.
5. Never change GitHub, cloud or server settings without asking. Show the command, then ask.
6. In chat, show only the count of Pass / Fail / Unknown and the Fail items as a short list.

## What Claude can check itself

```bash
gh api repos/{owner}/{repo} --jq '{private, visibility, security_and_analysis}'
gh api repos/{owner}/{repo}/branches/main/protection        # 404 = main is not protected
gh api repos/{owner}/{repo}/vulnerability-alerts -i          # 204 = Dependabot alerts on
gh api repos/{owner}/{repo}/collaborators --jq '.[] | "\(.login) \(.role_name)"'
grep -qE '^\.env' .gitignore && echo ".env ignored" || echo ".env NOT ignored"
git log --all --oneline -- '*.env' '*.pem' '*.key' | head     # secrets ever committed?
```

Infrastructure items, such as servers, cloud consoles and backups, are usually outside Claude's
reach. Ask the user, and mark Unknown when nobody knows.

## Template: `docs/project-security.md`

```markdown
# Project Security Checklist

Last reviewed: <YYYY-MM-DD>
Status values: Pass / Fail / N/A / Unknown

## A. Project setup (before building)

### Repository
- [ ] Repository is private (or public on purpose) - Owner: <role> - Status:
- [ ] `main` is protected: PR required, at least 1 review, no force push - Owner: - Status:
- [ ] Dependabot alerts and security updates on - Owner: - Status:
- [ ] Secret scanning / push protection on (if available on the plan) - Owner: - Status:
- [ ] `.env` and key files are in `.gitignore`; no secrets in git history - Owner: - Status:

### People and access
- [ ] Two-factor login on GitHub, cloud, email and domain accounts for everyone - Owner: - Status:
- [ ] Each person has only the access they need (least privilege) - Owner: - Status:
- [ ] Only named people can deploy to production - Owner: - Status:
- [ ] Shared accounts and passwords avoided; a password manager is used - Owner: - Status:

### Configuration baseline (ISO 27001 A 8.9, 8.31)
- [ ] `docs/config-baseline.md` lists the secure settings per environment (dev, staging,
      production): debug off, HTTPS, headers, CORS, session settings, encryption, log level,
      allowed ports. Values only, never secrets. Changes go through PRs - Owner: - Status:

### Secrets
- [ ] Production secrets live in a secret manager or the host's environment settings, never in chat or the repo - Owner: - Status:
- [ ] Development, staging and production use different keys and databases - Owner: - Status:

### Third parties and compliance
- [ ] List of third-party services and the data each one receives - Owner: - Status:
- [ ] Privacy and legal rules that apply are known (data privacy law, client contract) - Owner: - Status:
- [ ] Where client data is stored (country/region) is agreed with the client - Owner: - Status:

## B. Go-live (before the first production release)

### Infrastructure
- [ ] Server / OS / runtime on supported versions with automatic security updates - Owner: - Status:
- [ ] Database not reachable from the internet; only the app can connect - Owner: - Status:
- [ ] Firewall or security group allows only needed ports (e.g. 443) - Owner: - Status:
- [ ] HTTPS certificate set up with automatic renewal - Owner: - Status:
- [ ] Cloud accounts: no root/owner account in daily use, billing alerts on - Owner: - Status:

### Operations
- [ ] Backups run automatically, are stored separately, and a restore was tested - Owner: - Status:
- [ ] Logs are kept, and someone gets alerts for errors, failed logins and downtime - Owner: - Status:
- [ ] Incident plan: who to call, how to take the app offline, how to rotate keys, who tells the client - Owner: - Status:
- [ ] Rollback plan for a bad release - Owner: - Status:

### Testing
- [ ] Live-app scan (e.g. OWASP ZAP baseline) run against staging - Owner: - Status:
- [ ] Penetration test by an outside tester, for apps with sensitive data or a big launch - Owner: - Status:

## C. Ongoing (after release)

| Task | How often | Owner | Last done |
|------|-----------|-------|-----------|
| Update dependencies and fix scan alerts | Monthly | | |
| Review `docs/risk-register.md`: overdue fixes, accepted risks due for review | Monthly | | |
| Check production still matches `docs/config-baseline.md` | Quarterly | | |
| Review who has access; remove people who left | Quarterly, and when someone leaves | | |
| Test restoring a backup | Quarterly | | |
| Rotate production secrets | Yearly, and after any leak or staff change | | |
| Review this checklist | Yearly, and before big releases | | |
```

## Part C at session start

When `docs/project-security.md` exists, check the "Last done" column. If a task is overdue,
mention it in one line at the start of the session. Do not block the work.
