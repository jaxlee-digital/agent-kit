# Code checklist (WCAG 2.2 AA)

- [ ] Actions are `<button>`, navigation is `<a href>`. No clickable `<div>`/`<span>`.
- [ ] Every control has an accessible name (visible label, `aria-label` only when no visible text is possible).
- [ ] Every form field has a `<label>`; errors are text, linked to the field (`aria-describedby`), and announced.
- [ ] ARIA only where native HTML can't do it, and only spec-defined attributes and values.
- [ ] Focus is visible (`:focus-visible`), never removed with `outline: none` alone.
- [ ] Opening a dialog moves focus into it, traps it inside, and returns it on close.
- [ ] Dynamic content updates use `aria-live` (polite unless urgent) or move focus.
- [ ] One `<h1>`; headings don't skip levels; landmarks present.
- [ ] Images have meaningful `alt` or `alt=""`.
- [ ] Meaning never carried by color alone.
- [ ] Contrast: text 4.5:1, large text 3:1, UI components and focus indicators 3:1.
- [ ] `prefers-reduced-motion` respected; no autoplaying motion without pause.
- [ ] Targets at least 24 by 24 CSS px.
- [ ] Works at 200% zoom and 320 px wide.
- [ ] `lang` set; link text makes sense out of context.
