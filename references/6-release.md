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
- [ ] No open Critical or High findings from phase 5, or each one is accepted in writing by the user.

**Configuration**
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

**After release**
- [ ] Logging and alerts cover logins, permission failures and errors.
- [ ] Someone owns patching the dependencies.

## Report
Give the list with Pass/Fail/Unknown and a one-line verdict: **Ready**, or **Not ready: <items>**.
Add the verdict to the release PR or release notes.
