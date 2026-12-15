---
name: document-infra
description: "Use the moment anything outlives the session (service, cron, webhook, key, DNS, outside config). Writes or updates its infra README in the same turn."
metadata:
  last_verified: "2026-12-15"
  origin: "Nova workspace skill document-it, AGENTS.md Document What You Create"
---

# Document infra

**Same turn as the change.** Not later.

1. **Where:** `infra/<name>/README.md`, short kebab-case name matching the service. Supporting files (compose, env templates, scripts) live beside it.
2. **Template:** `templates/infra-readme.md`. Every section present; "N/A" only when truly not applicable.
3. **Common commands must be copy-pasteable:** start, stop, restart, status, logs, config path, where the API key lives (path only), curl examples, how to update the image, how to check the data.
4. **Secrets:** name the file that holds them. Never the value.
5. **Operating goals check:** cuts subscriptions? least privilege and encrypted? data in plain, portable formats? documented? Flag any goal it violates and why it's worth it.
6. **Completeness test:** could someone on a fresh session reconstruct it, operate it from the terminal and shut it down using only this file? If not, keep writing.
7. **Changes:** update the README in the same change and add a dated line under Decisions / history.

Not here: one-off debug commands (daily log), skills and principles (own homes), things the owner set up himself (ask before documenting).
