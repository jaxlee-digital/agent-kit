# AGENTS.md

## Project overview
<one line: what this is>. Stack: <framework, database, jobs, front end, tests, deploy, monitoring>. Versions live in <lockfiles>; don't restate them here.

## Development setup
<how the dev environment runs; whether agents run inside it; the one command a human uses>

## Security considerations
**Prohibited (require human approval):**
1. Never read/edit encrypted credentials or key files
2. Never run migrations, seeds or direct DB commands (generating migration files OK)
3. Never install or add dependencies; never loosen the install policy
4. Never deploy or modify production
5. Never modify `.env` files or secrets

**Sensitive files (modify OK, explain for human review):** <auth controllers, user model, auth config, routes, middleware, personal data>

Flag security vulnerabilities to a human. Don't fix them autonomously.

## Git workflow
<read-only for agents, or the allowed operations>. Commit and PR rules: <link to standards/git.md or inline>.

## Architecture
~~~
<tree of the directories that matter, one comment each>
~~~
<one short section per non-obvious pattern: authorization, write paths, content formats, theming>

## Code style
Lint commands: <ruby / css / js>. Only new or modified code must pass.
<house rules beyond agent-kit standards/code/*>

## Accessibility
A release requirement. <WCAG level>. Verify against the spec, don't pattern-match. Native HTML over ARIA; no ARIA is better than bad ARIA. Keyboard reachable and operable with visible focus. Contrast 4.5:1 / 3:1, checked. Dynamic updates use `aria-live` or focus management. <project-specific notes: style guide, components, testing tools>

## Legacy patterns
Not used in new code. Migrate as files are touched, no bulk rewrites:
- <old> → <new>

## Testing
Ask whether tests are wanted after code changes. <framework, layout, commands, network allowlist>

## Deployment
<tool, config files>. Agents never deploy.

## Documentation
Prompt for doc updates only when a change affects dev commands, setup or deploy, or contradicts this file or a README.
