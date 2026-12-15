---
name: code-review
description: "Use before handing over substantive code: features, refactors, logic fixes, migrations, auth/secrets/APIs. A second model reviews. Skip typos and docs."
metadata:
  last_verified: "2026-12-15"
  origin: "Nova workspace skill code-review"
---

# Code review

The drafting model reviews its own work badly. A different model reads the diff cold.

## When
**Always:** features, multi-file refactors, logic fixes, schema changes, auth/secrets/payments/external APIs, production surfaces, anything the owner calls important.
**Skip:** one-liners, typos, renames, formatting, comments, docs.
Unsure: review. A spare review is cheap; a missed bug is not.

## Flow
1. **One logical change** per review. Split unrelated work.
2. **Get the diff:** `git -C <repo> diff --cached > /tmp/review.patch` (or `git diff <base>...HEAD`). Over ~500 lines: split into chunks.
3. **Reviewer:** a different model from the drafter (profile `hosts.md`; e.g. a local `qwen3:32b`, fallback `gpt-oss:120b`). Give it `references/review-prompt.md` plus the diff and the relevant `standards/code/` file. No tools needed.
4. **UI changes** also get `skills/accessibility-review` (at least its code checklist) before handoff.
5. **Triage** each finding:
   - blocker / important: fix, or push back with a reason.
   - nit: fix if cheap.
   - Reviewer clearly wrong (hallucinated function, misread diff): discard, note it.
   - "No issues": move on. Don't fish.
6. **Report** one line to the owner: "Drafted with <model>, reviewed with <model>: N issues, all addressed." Reviewer unavailable: say so and recommend a review before deploy. Never skip silently.
