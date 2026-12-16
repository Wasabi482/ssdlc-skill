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

## Errors
- Show users generic error messages. Keep stack traces and details in server logs only.

## Dependencies
- Add a dependency only when needed. Prefer maintained, widely used packages.
- Commit the lock file. Do not use known-vulnerable versions.
