---
name: handoff
description: "Use when wrapping up or pausing unfinished work. Writes a dated handoff file so a future session can resume without re-deriving context."
metadata:
  last_verified: "2026-12-15"
  origin: "Nova workspace skill handoff"
---

# Handoff

Audience: a future agent session with the standing instructions loaded but no memory of this work. The owner reads it too, so keep it scannable.

## Where
`handoffs/YYYY-MM-DD-<slug>.md`. One file per topic; when resumed and paused again, append a dated `## Resumed` section instead of a new file.

## Template
~~~markdown
# <Topic>: Handoff
**Date:** YYYY-MM-DD  **Status:** in-progress | paused | blocked | ready-for-review

## TL;DR
Where we are and the next move, in one paragraph.

## Context
Original ask, constraints, decisions made. Links.

## Current state
- Files: path, what changed
- Commits: sha on repo
- Services / external changes: links to infra docs

## Open threads
- [ ] next step
- [ ] decision needed: <question>
- [ ] blocker: <what unblocks it>

## Gotchas
## Resume checklist
1. Read this file. 2. git status on <repo>. 3. <first action>
~~~

## Rules
- **Don't invent state.** Unknown whether something was committed? Say so. Check `git status` and `git log`.
- No secrets, no long code dumps (link the file and commit), no speculative ideas (those go in the to-do list).
- Reply with the path, a one-line summary and the top open thread. Note it in the daily log.
- **Resuming:** read the newest matching file, run its checklist, then say "Resuming <topic>. Last state: ... Starting with ...".
- Archive to `handoffs/archive/` when the work ships.
