# Common fixes

| Rule | Fix |
|---|---|
| `image-alt` | Descriptive `alt`, or `alt=""` when decorative |
| `label` | Wrap the input in `<label>` or point `for` at its `id` |
| `color-contrast` | Adjust the token until it meets 4.5:1 (3:1 for large text) |
| `link-name` / `button-name` | Visible text, or `aria-label` for icon-only controls |
| `heading-order` | Don't skip levels |
| `landmark-one-main` / `region` | Put content in `<main>` and the proper landmarks |
| `aria-allowed-attr` / `aria-valid-attr-value` | Remove the ARIA or use it as the spec defines |
| `focus-visible` missing | Restore a visible focus style with 3:1 contrast |
| div with click handler | Replace with `<button type="button">` |
