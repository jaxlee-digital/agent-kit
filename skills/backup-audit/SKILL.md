---
name: backup-audit
description: "Use when asked what isn't backed up, after big file batches, or before reorganizing. Sorts files into backup tiers and reports gaps with fixes."
metadata:
  last_verified: "2026-12-15"
  origin: "Nova workspace skill backup-audit"
---

# Backup audit

Question: what here would the owner regret losing?

## Tiers
1. **Public-safe:** public repo is fine (site code, public posts, open projects).
2. **Private, backed up:** private repo (principles, drafts, skills, infra docs).
3. **Private, synced vault / local-only:** notes vault in its own private repo; daily logs and curated memory stay local but need an offline copy.
4. **Secret:** the secrets directory only. Never git. Out of scope here.
Unsure of a tier: ask.

## Procedure
1. **Inventory:** recently modified files (`find . -type f -not -path './.git/*' -printf '%T@ %p\n' | sort -rn | head -100`) and `du -sh */`.
2. **Backup state** per top-level directory: inside a repo? remote? last push? unpushed commits?
3. **Flag:** untracked but valuable; stale (unpushed work over 30 days); wrong tier (private content in a public repo); secrets in history (`skills/security-review`); no copy outside this machine.
4. **Report** to the audit log (last run date, counts, flagged items with a suggested fix each, resolved since last time). Reply with counts and the top 3 flags.

## Actions
- **Without asking:** push existing repos after a clean security review; add obvious build artifacts to `.gitignore`; update the audit log.
- **Ask first:** new repos (default private, owner identity from profile `repos.md`), reclassifying or moving files.
- **Always ask:** making anything public, deleting, force-pushing.

One remote is one copy. Tier 3 needs a periodic encrypted snapshot somewhere the owner chose; ask once and record the answer.
