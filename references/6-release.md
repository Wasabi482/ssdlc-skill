# Phase 6: Release gate

Goal: a quick pass/fail check before deploying. Check each item in the code and config you can
see. Mark it **Pass**, **Fail** (with the fix), or **Unknown** (with what the user must check by
hand, for example server settings Claude cannot see).

## First production release

Before the first release to production, also run Part B (Go-live) of the project security
checklist ([0-project-security.md](0-project-security.md)). Its Fail items count as Not ready.

## Checklist

**Requirements**
- [ ] Every requirement in `docs/requirements-traceability.md` for this release is "Yes", or the
      user agreed to ship without it.
- [ ] No open issues left in the release's milestones.

**Open findings**
- [ ] No open Critical or High findings from phase 5, or each one is in `docs/risk-register.md`
      as accepted, with the approver's name.
- [ ] No findings past their fix deadline.

**Security acceptance (ISO 27001 A 8.29)**
- [ ] The security requirements (S#) in this release were tested and pass.
- [ ] Release-level checks run on staging where possible (for example an OWASP ZAP baseline
      scan), with results recorded.

**Supply chain (A 5.21)**
- [ ] A dependency list (SBOM) is generated for this release if a tool is available
      (`syft . -o cyclonedx-json`, `npx @cyclonedx/cyclonedx-npm`, `cyclonedx-py`) and attached
      to the release.

**Configuration**
- [ ] Production matches `docs/config-baseline.md` (A 8.9), if it exists.
- [ ] Debug mode and verbose errors are off in production.
- [ ] Production secrets come from the environment or a secret manager, not from the repo.
- [ ] Default and test accounts or passwords are removed.
- [ ] CORS allows only the domains that need it.

**Transport and headers**
- [ ] HTTPS only, with HTTP redirected to it.
- [ ] Security headers are set: `Strict-Transport-Security`, `Content-Security-Policy`,
      `X-Content-Type-Options: nosniff`, `X-Frame-Options` or CSP `frame-ancestors`.
- [ ] Cookies are `Secure`, `HttpOnly` and `SameSite`.

**Access and data**
- [ ] Admin pages and internal endpoints are not public.
- [ ] Database migrations do not expose or delete data unintentionally.
- [ ] Backups exist before risky data changes.

**Change management (A 8.32)**
- [ ] Rollback plan for this release: how to undo it, including database migrations.
- [ ] The deploy is approved by a named person (not only the developer who built it).

**After release**
- [ ] Logging and alerts cover logins, permission failures and errors.
- [ ] Someone owns patching the dependencies.

## Report
Give the list with Pass/Fail/Unknown and a one-line verdict: **Ready**, or **Not ready: <items>**.

Then ask the user for the **sign-off**: who approves this release. Record in the release notes
(GitHub release or release PR): version, date, verdict, checks run, accepted risks (with
register IDs), rollback plan, and "Approved by: <name>, <date>". This is the security
acceptance and change approval evidence for ISO 27001 (A 8.29, 8.32). Never record an approval
the user did not give.
