# Phase 4: Build

## Work from an issue
- Every piece of work has a GitHub issue. If the user asks for something with no issue and it
  changes the traceability table, use the Change flow first. For a fix with no table change,
  still create a sized issue (ask first).
- Meet the issue's acceptance criteria and write unit tests for them while building: the
  normal case, edge cases, and the security rules that apply (for example, user A cannot read
  user B's data, invalid input is rejected).
- If the project has no test setup, propose the standard one for its stack and ask before
  adding it.
- If the work turns out bigger than its size label, tell the user. Split it into a new issue
  and show the added time.

## Test data (ISO 27001 A 8.33)
- Use generated or fake data in tests, fixtures and seed files. Never copy real production
  data into tests, the repo, or development databases.
- If production data is truly needed (for example to reproduce a bug), ask the user first,
  mask or anonymize it, record the approval in the PR, and delete it when done.

## Code from others (ISO 27001 A 8.30, 5.21)
- Code from contractors, copied snippets and AI-generated code (including Claude's) follow the
  same rules, tests and review as any other code. Nothing is merged unreviewed.
- When adding a dependency, check its license fits the project (for example, flag GPL/AGPL in
  closed-source client work) and that it is maintained.

## Branches and PRs

Read the **PR mode** line at the top of `docs/requirements-traceability.md`. If it is missing,
use the default and add the line.

- **Per issue (default):** one branch per issue, `<issue-number>-short-name`, and one PR per
  issue with `Closes #<n>` in the PR description.
- **Per milestone (only when the user asks for it):** one branch per milestone (that is, per
  module), `milestone-<module>`. Commit each issue separately, with `#<n>` in the commit message.
  Open one PR when the milestone's issues are done, listing every issue with `Closes #<n>`.

When the user switches modes, update the PR mode line. Do not switch on your own.

After an issue is fixed, finish phase 5 (Verify). Then push and open the PR, per issue or per
milestone depending on the mode.

## Secure coding rules

Apply these while writing code. Point out a violation as soon as it appears in code you are
writing or changing.

## Input and output
- Validate all input on the server: type, length, format, allowed values. Prefer allow-lists.
- Use parameterized queries or the ORM. Never build SQL or shell commands by joining strings.
- Encode output for its context (HTML, attribute, URL, JS). Use the framework's escaping and
  avoid raw-HTML features unless the content is sanitized.
- For file uploads: check type and size, store outside the web root, generate the file names.

## Auth and access
- Check permission on the server in every handler, including record ownership.
- Hash passwords with bcrypt, scrypt or argon2. Never store them in plain text or with MD5/SHA1.
- Sessions and tokens: secure, httpOnly and SameSite cookies; expiry; invalidate on logout and
  password change.

## Secrets and data
- No secrets, keys or passwords in code, config files in git, or logs.
- Do not log passwords, tokens or full personal data.
- Use HTTPS for every outside call. Do not turn off certificate checks.
- Encrypt the fields and files marked "encryption at rest" in the requirements, using the
  framework's or platform's tested encryption. Keys come from a secret manager or the host's
  key service, never from the code, and can be rotated.
- Write the audit trail entries the requirements ask for (who, what, when), and never put
  passwords or full personal data in them.

## Errors
- Show users generic error messages. Keep stack traces and details in server logs only.

## Dependencies
- Add a dependency only when needed. Prefer maintained, widely used packages.
- Commit the lock file. Do not use known-vulnerable versions.
