# Docs

## READMEs
- Answer three questions: what lives here, how to work with it, what not to do.
- Add one where a directory is non-obvious. Skip self-explanatory folders. A stale README is worse than none.
- Top-level README is the front door: purpose, quick start, where to look next.

## Decisions
- Write a short ADR (`templates/adr.md`) for any choice that will confuse someone in six months.
- Capture what was decided and why, not a narration of steps.

## Running services
Anything stood up (container, cron, webhook, automation, API key, config outside the repo) gets a doc from `templates/infra-readme.md` with every section filled (or "N/A"). Test: could someone reconstruct it and operate it from the terminal without reading upstream docs? If not, the doc is incomplete. Update the doc in the same change.

## When to update docs
Prompt for a doc update only when a change affects dev commands, setup or deploy, or contradicts an `AGENTS.md` or README. Skip it for routine changes.

## Conventions
- Kebab-case filenames. `YYYY-MM-DD-slug.md` for time-ordered content.
- Link, don't copy. One source of truth per fact.
- Code blocks over prose for commands.
