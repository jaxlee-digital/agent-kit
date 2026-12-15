---
name: exposure-audit
description: "Use before making a repo or path public, or when asked if something is safe to share. Classifies files; scans secrets, PII, network details. Advises only."
metadata:
  last_verified: "2026-12-15"
  origin: "Nova workspace skill workspace-audit"
  allow_private_examples: true
---

# Exposure audit

Different from `security-review` (blocks credentials in commits) and `privacy-scrub` (cleans one post). This classifies whole paths.

## Rules
- **Default deny.** Unsure: more private.
- **Recommend, never publish.** The owner decides.
- **Never echo flagged content.** File, line and pattern type only.
- **Block** on any secret or local-only content in a proposed-public path.
- **People and addresses** get surfaced for the owner's decision even when technically public.

## Procedure
1. **State the scope and target** ("skills/ as candidate for a public repo").
2. **Secret scan first** (`skills/security-review`). A hit stops the audit.
3. **Personal data:** emails (minus example/noreply), phone numbers, street addresses, SSN-shaped numbers.
   ~~~bash
   grep -rIn -E '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}' "$SCOPE" --exclude-dir=.git | grep -viE 'example\.|noreply|test@'
   grep -rIn -E '\(?[0-9]{3}\)?[-. ][0-9]{3}[-. ][0-9]{4}' "$SCOPE" --exclude-dir=.git
   ~~~
4. **Internal network:** private and tailnet IP ranges, `*.ts.net`, internal hostnames and service names from profile `scrub-terms.md`.
   ~~~bash
   grep -rIn -E '\b(10|192\.168|172\.(1[6-9]|2[0-9]|3[01]))\.[0-9.]+\b|\b100\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\b|\.ts\.net\b' "$SCOPE" --exclude-dir=.git
   ~~~
5. **People:** names from `scrub-terms.md`. Surface, don't block.
6. **Classify** each path: public-safe / private-backed-up / private-synced / local-only / secret, with a one-line reason.
7. **Report:** scan counts, classification counts, blockers, a recommendation (publish / private repo / keep local / scrub then re-audit). Save it with the date so the next audit can compare.

## Making something public-safe
Replace addresses with placeholders, move site-specific content into that site's docs, split files that are mostly generic, then re-audit. Files fundamentally about the owner's life stay private.

## Watch for
Drift (generic files collect personal details), stale name and host lists, and composed leaks (two harmless files that together expose more).
