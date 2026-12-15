# Code: general

Defaults unless a project has its own conventions. Then the project wins: **follow existing patterns in the codebase.**

## Values
1. **People first.** Clarity beats cleverness. Humans maintain this.
2. **UX, tests and architecture are not optional.**
3. **Maintainability is scalability.** Expect to own it for years.
4. **Accessibility is a priority.** A release requirement, not a feature (`../accessibility.md`).
5. **Sustainability:** efficient code, sane hosting, burnout-resistant systems.

## Change discipline
- **Every change reduces or maintains complexity.** Remove dead code, consolidate duplication. The burden of proof is on adding complexity; flag bloat.
- **Keep diffs minimal.** Change only what the task needs.
- **Ask before refactoring.** Describe what, why and the expected outcome. Never refactor silently.
- **Test-drive refactors.** Run the covering tests before and after. If coverage is missing, add it first (with the owner's OK).
- **Abstract only with 3+ real call sites.** Prefer duplication over the wrong abstraction.
- **Small methods, single responsibility, names that reveal intent.**
- **Keep knowing separate from doing.** Code that describes something (rules, definitions, config) doesn't also act on it (build DOM, edit records, handle events). One module per kind of work. No pass-through methods that only forward to another module.
- **No code comments in new code.** Write self-evident code; put the rationale in the PR or chat. Existing comments can stay.
- **Ship small vertical slices.** Feature flags over long-lived branches.

## Legacy code
Migrate as files are touched. No bulk rewrites. Each project lists its legacy patterns and their replacements in its `AGENTS.md`.

## Dependencies
- **Fewer is better.** Platform and framework built-ins first. Custom code under about 50 lines beats adding a dependency.
- **Ask before adding any dependency, framework or service.**
- **Supply chain:** no git-URL dependencies. Keep install-time protections on (npm: `ignore-scripts`, `allow-git=none`, a minimum release age for new versions). Never propose loosening them.

## Linting
- Use the linter and formatter the community uses for the language, with the project's config.
- **Only new or modified code must pass.** The whole codebase doesn't have to.
- Existing violations live in a suppressions file (for example ESLint bulk suppressions). After fixing some, prune the file and commit it.

## Tests
- **Ask whether tests are wanted** after a code change. Don't skip silently; don't add without asking.
- Real tests, not coverage theater. Never tests that only exercise mocks.
- Block real network calls in tests (WebMock or equivalent) with an explicit allowlist.

## Accessibility
**A priority, on equal footing with security.** WCAG 2.2 AA minimum, verified against the spec. Full standard: `../accessibility.md`. Procedure: `skills/accessibility-review`. If it can't ship accessibly, it doesn't ship.

## Anti-patterns
- Tribal knowledge. If onboarding needs a conversation, the docs are wrong.
- Over-engineering on day one.
- Inaccessible UI. If a screen reader can't use it, it isn't done.
- **Review substantive changes** (`skills/code-review`).
