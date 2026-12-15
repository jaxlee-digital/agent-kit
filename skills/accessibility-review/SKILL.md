---
name: accessibility-review
description: "Use before shipping any UI change (pages, CSS, JS, forms, embeds, media) or reviewing a UI diff. WCAG 2.2 AA checks; critical/serious issues block."
metadata:
  last_verified: "2026-12-15"
  origin: "Nova workspace skill a11y-audit, owner's work practice"
---

# Accessibility review

Accessibility is a release gate (`standards/accessibility.md`). This is how to check it.

## Scope
- **Running page available:** do the full review below.
- **Diff only (no running page):** do step 6 (code checklist) and say the runtime checks are still owed.
- Pick a representative set: home, a content page, a form, and everything new in the change.
- Skip only for content that reuses existing components with no new markup, and say so.

## Procedure
1. **axe-core** (full WCAG rule set):
   ~~~bash
   podman run --rm --network host -v /tmp/a11y:/out:Z docker.io/dequeofficial/axe-core-cli:latest \
     "$URL" --tags wcag2a,wcag2aa,wcag21a,wcag21aa,wcag22aa --save /out/axe.json --chrome-options=no-sandbox
   ~~~
2. **Lighthouse** accessibility category (a second engine, catches some different things):
   ~~~bash
   podman run --rm --network host -v /tmp/a11y:/out:Z docker.io/femtopixel/google-lighthouse \
     "$URL" --only-categories=accessibility --output=json --output-path=/out/lh.json --chrome-flags="--headless --no-sandbox"
   ~~~
3. **Keyboard pass** in a real browser: `Tab` from the top. Visible focus on everything, logical order, `Enter`/`Space` operate controls, `Shift+Tab` reverses, `Esc` closes overlays, no traps, skip link works.
4. **Screen reader spot-check** (VoiceOver, NVDA or Orca) on anything new: names, roles, states and announcements make sense; dynamic updates are announced; headings and landmarks give a usable outline.
5. **Zoom, reflow, motion, contrast:** 200% zoom and 320 px width without horizontal scroll; reduced-motion setting honored; measure contrast of any new color pair (`references/checklist.md` has the ratios).
6. **Code checklist** on the diff: `references/checklist.md`. Covers div-as-button, missing names and labels, ARIA misuse, focus handling, color-only meaning, heading order.
7. **Visual pass (advisory):** screenshots at desktop, tablet and phone through a vision model for low-contrast text over images, weak affordances, small touch targets. Verify any flag on the real page before reporting.

## Gate
- **critical / serious:** block. Fix before shipping.
- **moderate:** fix now unless the owner agrees to a dated follow-up.
- **minor:** fix if cheap, otherwise note it.
- Never silence a rule, add `aria-hidden` to focusable content, or remove focus styles to pass.

## Report
~~~
Accessibility review: <site/page> @ <commit or preview>
axe-core:   N violations (C critical, S serious, M moderate, m minor)
Lighthouse: <score>
Keyboard:   pass / fail (<what>)
Screen reader: pass / fail / not run (<why>)
Zoom/contrast/motion: pass / fail
Fixes: - <rule>: <one-line fix>
Recommend: ship / fix then ship / blocked
~~~
Keep the history (date, URL, counts) in the project's docs so the trend is visible.

Common fixes: `references/common-fixes.md`.
