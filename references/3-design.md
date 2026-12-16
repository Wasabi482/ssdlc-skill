# Phase 3: Design (15-minute threat model)

Goal: find what can go wrong before it is built, while it is cheap to change.

## Steps

1. **Sketch the flow:** user → frontend → API → database / third-party services. Mark where
   data crosses a trust boundary: browser to server, server to an outside service, user to admin.
2. **Ask the STRIDE questions** at each boundary:

| Letter | Threat | Question |
|---|---|---|
| S | Spoofing | Can someone pretend to be another user or service? |
| T | Tampering | Can someone change data in transit, in a request, or in storage? |
| R | Repudiation | Could someone deny doing an action because nothing was logged? |
| I | Information disclosure | Can data leak through responses, errors, logs or URLs? |
| D | Denial of service | Can someone overload it (no limits, expensive queries, large uploads)? |
| E | Elevation of privilege | Can a normal user reach admin actions or other users' data? |

3. **Record only real threats**, each with its mitigation, in the issue's Security notes. A mitigation that adds new work becomes an S# requirement: follow the Change flow (ask first).
   Usually 3–6 rows.

## Common design choices to check
- Authorization is checked on the server for every request, not only hidden in the UI.
- Use the framework's tested auth, session and crypto features. Do not write your own.
- IDs in URLs are not enough protection on their own. Still check ownership.
- Secrets come from environment variables or a secret manager.
- Fail closed: when something errors, deny access.
