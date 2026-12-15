# Code: JavaScript

- **Lint/format:** the project's ESLint (and Prettier, if used) config. Only new violations fail; existing ones live in the suppressions file.
- **Progressive enhancement.** Pages work without JavaScript; scripts add to them.
- **No framework for small sites.** In Rails apps: Turbo + Stimulus. No jQuery in new code.
- **Untrusted data:** `textContent`, never `innerHTML`. No secrets client-side.
- **Accessible by default** (`../accessibility.md`): real `<button>` and `<a>`, visible focus, labels on every input, focus management for dialogs, `aria-live` for dynamic updates.

## Plain over clever (house style)
- Braces on every `if`/`else`/loop, on their own lines. Exception: an exit-only guard on one line, `if (!target) return null;`
- Consecutive one-line guards are grouped, followed by a blank line. At most two in a row: combine related conditions into a named value (`const blocked = ...`) or move the chain into a named function.
- Don't nest an `if` inside an `if`. Invert to an early return or move the inner branch into a named function.
- Several branches comparing the same value: `switch`.
- Choosing one of several equal answers: `if` / `else if` / `else`, each returning its answer. Guard returns are only for exiting early.
- Blank line before a function's final `return` when statements precede it, and before an `if`/`for`/`while`/`switch`/`try` block that follows a statement.
- Blank line after a run of `const`/`let` declarations.
- One step per statement, with named intermediate values. No nested expressions.
- `||` with an explicit default over `??`, unless `""`, `0` or `false` must survive. Optional chaining is fine.
- `concat`/`Object.assign` over spreading into literals. Ternaries only when both arms are single values.
- Small named functions over inline lambdas that hold logic.
- Use the platform's words: elements connect and disconnect; building and removing is set up and tear down. Not "mount", not "chrome".
