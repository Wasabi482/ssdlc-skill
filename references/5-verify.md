# Phase 5: Verify (before PR / merge)

Goal: check the change before it is merged.

## 0. Run the unit tests (before every push)

Run the project's full unit test suite, not only the new tests. Find the command in the
project (`package.json` scripts, `pytest`, `go test ./...`, `php artisan test`, `mvn test`, ...).

- **All pass:** continue.
- **Any fail:** do not push. Fix the failure and run the tests again. If the failure is not
  caused by this change, tell the user and ask how to proceed.
- **No tests exist for the changed code:** write them first (see phase 4).

Report the result in the PR's Security notes (for example "Unit tests: 48 passed").

## 1. Run the scanners the project already has

Detect the stack from its files and run what is available. If a tool is missing, say so and
suggest it; do not install it without asking.

| Stack (file) | Dependency scan |
|---|---|
| `package.json` | `npm audit --omit=dev` (or `pnpm audit` / `yarn npm audit`) |
| `requirements.txt` / `pyproject.toml` | `pip-audit` |
| `go.mod` | `govulncheck ./...` |
| `composer.json` | `composer audit` |
| `Gemfile` | `bundle audit` |
| `pom.xml` / `build.gradle` | OWASP dependency-check, if configured |

Secret scan: `gitleaks detect --no-banner` if it is installed. Otherwise grep the diff for
key-like strings (`api_key`, `secret`, `password=`, `BEGIN PRIVATE KEY`, `AKIA`).

Static analysis: run `semgrep --config auto` only if it is installed or already used in the
project.

License check (ISO 27001 A 5.21): for new or updated dependencies, run the stack's license tool
if installed (`npx license-checker --summary`, `pip-licenses`, `go-licenses report ./...`).
Flag licenses that may not fit the project (GPL/AGPL in closed-source work, no license at all).

Test data check (A 8.33): make sure the diff adds no real personal data to tests, fixtures,
seed files or logs.

## 2. Security review of the changed code
Use the `owasp-security-check` skill on the changed files (`git diff` against the base branch).

## 3. Check against the requirements
- Are the issue's acceptance criteria met?
- Is each requirement from phase 1 linked to this issue implemented? Is there a test for the important ones,
  especially access control (user A cannot reach user B's data)?
- Is each mitigation in the threats table done? Update its status.

## 4. Report
Add a **Security notes** section to the PR description: checks run (tests, scans, license
check, review), findings by severity with file:line and the fix, and open risks.

Critical or High findings should be fixed before merging; the user decides. Every finding not
fixed in this PR goes to `docs/risk-register.md` with a fix-by date from its severity deadline
(Critical 7 days, High 30, Medium 90), or as an accepted risk approved by the user. See
[risk-register.md](risk-register.md).

## 5. Update the traceability table
When the requirement is fully working, set its **In system** to "Yes" (or "Partial" if some
of its issues are still open) and mention the update in the reply. This column does not need
approval; row changes do (see the Change flow).
