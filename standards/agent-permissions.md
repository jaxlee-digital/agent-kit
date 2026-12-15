# Agent permissions

Three tiers. A project's own `AGENTS.md` fills in the specifics (`templates/project-AGENTS.md`).

## 1. Prohibited without human approval
- Reading or editing encrypted credentials, key files, `.env` files or anything in a secrets store.
- Running migrations, seeds or direct database commands. (Generating a migration file is fine.)
- Installing or adding dependencies (`bundle install`, `npm install`, new gems or packages).
- Loosening the dependency install policy (see `code/general.md`, Dependencies).
- Deploying or touching production.
- Git write operations in repos the agent doesn't own (commit, push, merge, branch, rebase). Read-only git is fine.

## 2. Sensitive: allowed, but called out for review
Authentication and session code, the user model, auth configuration, routes, middleware that runs on every request, anything handling personal data. Explain the change plainly so a human can review it.

## 3. Everything else
Normal work, following the standards.

## Always
- **Flag security vulnerabilities to a human. Don't fix them autonomously.**
- **Flag user-facing or data-corrupting bugs immediately,** even if they're off-task.
- Escape user input before it reaches a shell (Ruby: `Shellwords.escape`).
