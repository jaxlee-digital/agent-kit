# Accessibility

**Accessibility is a priority, not a feature.** It is a release requirement on everything user-facing, on equal footing with security. If something can't be shipped accessibly, it doesn't ship.

## The bar
- **WCAG 2.2 AA** minimum (2.1 AA where a project pins it). Not "AA-ish".
- **Verify against the spec, don't pattern-match.** Look up the success criterion when unsure.
- **Never silence a violation to pass a check.** Fix it, or write down a justified exception the owner approved.
- No exceptions for "decorative" features, no "we'll fix it later".

## Build defaults
- **Semantic HTML first.** `<button>` for actions, `<a>` for navigation, landmarks (`<header>`, `<nav>`, `<main>`, `<footer>`), one `<h1>`, no skipped heading levels.
- **Native over ARIA.** Only spec-defined ARIA, used as documented. No ARIA is better than bad ARIA.
- **Every control has an accessible name.** Icon-only buttons and links get a label. Every input has a `<label>`.
- **Keyboard:** everything reachable and operable, logical order, visible `:focus-visible`, no traps, `Esc` closes overlays. A skip link to main content.
- **Contrast:** 4.5:1 for body text, 3:1 for large text, UI components and focus indicators. Measure it.
- **Never color alone** to carry meaning (errors, status, links in body text).
- **Images:** meaningful `alt` text, or `alt=""` when decorative.
- **Forms:** errors identified in text, tied to the field, announced. Don't clear input on error.
- **Dynamic updates:** `aria-live` or deliberate focus management.
- **Motion:** respect `prefers-reduced-motion`. No autoplaying motion without a pause.
- **Zoom and reflow:** works at 200% zoom and at 320 px wide without horizontal scrolling.
- **Targets:** at least 24 by 24 CSS px (WCAG 2.2); aim for 44 on touch.
- **Language:** `lang` on `<html>`. Media gets captions; audio gets transcripts.
- **Plain language.** Link text that makes sense on its own ("Read the setup guide", not "click here").

## Testing
Automated tools catch roughly a third of issues. Run them, then test by hand. The procedure is `skills/accessibility-review`.

## Where it shows up
- `code/general.md`, `code/css.md`, `code/javascript.md` point here.
- `skills/code-review` runs an accessibility check on any UI diff.
- Project `AGENTS.md` files carry an Accessibility section (`templates/project-AGENTS.md`).
