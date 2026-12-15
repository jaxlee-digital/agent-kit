# Code: CSS and SCSS

Accessibility comes first: contrast, focus styles, reduced motion and reflow follow `../accessibility.md`.

- **Never `!important`.** It signals a specificity or structure problem. Fix that instead.
- **Grid over flex** for layout.
- **Responsive:** `clamp()`, relative units and intrinsic sizing before breakpoints. Set a maximum readable width.
- **Colors through semantic tokens** (`var(--...)`), never raw hex, named colors or Sass color variables in component styles. Enforce with stylelint. Intentionally theme-invariant colors (over photos, brand marks) get a disable comment with the reason.
- **Theming (light / dark / system):** store the choice in a cookie, render it server-side as `html[data-theme]`, and resolve `system` with `prefers-color-scheme` in CSS. No JavaScript at first paint. Theme lives in CSS only, never in cached markup.
- **Reduced motion:** CSS `@media (prefers-reduced-motion)`, plus a server-side swap for animated assets.
- **Style guide is the spec.** Change a shared pattern: update the guide in the same change. Touch a screen: replace one-off styling with the documented pattern. Need something missing: add it to the guide, don't invent a local variant.
