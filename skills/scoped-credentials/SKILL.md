---
name: scoped-credentials
description: "Use when an agent needs a new or replacement key, or anyone suggests full or owner access. Narrowest scope, owner issues it, tested, expiring."
metadata:
  last_verified: "2026-12-15"
  origin: "Owner's agent-access principle, 2026-12-15"
---

# Scoped credentials

Standard: `standards/agent-access.md`.

## Procedure
1. **Name the job** in one sentence ("open PRs on the agent-kit repo").
2. **Pick the identity:** the agent's own account (profile `repos.md`). Never the owner's.
3. **Specify the scope** before anything is created:
   - resources (which repos, zone, mailbox)
   - permissions (minimum read/write per resource)
   - expiry (30 to 90 days)
   - network limits, if available
   If the job seems to need admin rights, split it: the owner does the admin step once (create the repo, add the member), the agent gets the narrow token.
4. **Give the owner the exact click path** to create it. The owner issues it.
5. **Store it without seeing it in chat:** a secrets broker request, or the owner writes it to the private secrets directory (mode 600). If it was pasted somewhere it shouldn't be, treat it as burned and rotate.
6. **Test:** positive (the job works) and negative (an out-of-scope call is refused). Report results, never the value.
7. **Document:** the service's infra doc gets a Credentials line: name, scope, file path, expiry date, revoke link.
8. **Track expiry:** add a dated to-do a week before it expires.
9. **On failure** (401/403): check expiry and scope first. Report it to the owner with the fix. Don't swap in a broader credential to get past it.
10. **Revoke** when the job ends.

## Never
- Use the owner's personal token, cookie or session.
- Ask for "all repositories" or admin scopes for convenience.
- Print, log or commit a credential.
