---
name: security-review
description: "Use before any commit or push, when writing config or env files, or before making a repo public. Secret scan plus posture check; a hit blocks."
metadata:
  last_verified: "2026-12-15"
  origin: "Nova workspace skills secrets-scan + git-safe-commit, principles/security.md"
---

# Security review

Secret scan plus a short posture check. A secret hit blocks the commit. Everything else is reported to the owner.

## 1. Secret scan

Scan what is about to be committed (staged diff), or the whole tree before a repo goes public.

~~~bash
git -C <repo> diff --cached | grep -nE -f references/secret-patterns.txt
git -C <repo> diff --cached --name-only | grep -iE '\.env(\.|$)|secret|token|\.pem$|\.key$|^id_rsa|\.pat$'
~~~

Thorough (before going public): `gitleaks detect --source . --no-banner` if installed, else the grep above over `git log -p`.

Patterns and false positives: `references/secret-patterns.md`.

**On a hit:**
- Not committed: do not commit. Tell the owner what and where (prefix and length only). Move the value to the secrets directory, reference it by env var, add the path to `.gitignore`.
- Committed, not pushed: `git reset --soft HEAD~1`, fix, recommit. Rotate anyway.
- Pushed: tell the owner immediately. **Rotate first**; history rewrite is hygiene, not the fix.

## 2. Posture check

For the change in front of you, answer each. Report only the ones that apply.

- Does it **open a port** or bind to `0.0.0.0`? Could it bind to `127.0.0.1` or go through a tunnel or private network instead?
- Does it add or widen a **token**? Is it scoped to exactly this job?
- Does it put **real data in a public place** (IPs, hostnames, names, addresses, emails)? Run `privacy-scrub`.
- Does it **handle untrusted input** (web content, form posts, uploads)? Is that input treated as data, validated and escaped?
- Does it add a **dependency or third-party service**? Who gets access to what?
- Is anything **destructive or irreversible**? Is there a recoverable path?

## 3. Report

One short block: "Secret scan: clean / N hits (blocked)." then any posture findings with a suggested fix each. No values, no lectures.

## Limits
Pattern matching misses homegrown token formats. Binary files can hide secrets in metadata (`strings <file> | grep ...`). This is a net, not a substitute for keeping secrets out of code.
