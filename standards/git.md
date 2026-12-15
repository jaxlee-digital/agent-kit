# Git

## Commits
- American English.
- Subject: short imperative, under about 60 characters, no trailing period. Type prefix (`feat`, `fix`, `docs`, `chore`, `refactor`, `test`, `infra`) where the repo uses them.
- Body only when the why isn't obvious.
- One logical change per commit. No AI tells or emojis unless the repo already does it.

## Safety
- Secret scan before every commit (`skills/security-review`).
- Stage specific files. Never sweep unrelated local changes into a commit.
- `pull --rebase` before push.
- **Never** force-push, `reset --hard` a pushed branch, or set global credential helpers or emails without explicit approval.
- Credentials go through a per-repo credential helper or SSH, never `https://user:token@` URLs.
- In repos the agent doesn't own (work repos), git is read-only unless the project says otherwise (`agent-permissions.md`).

## Pull requests
- Small, reviewable, one purpose. Title follows the commit subject rules.
- "What changed" is a prose summary: features added, bugs fixed, behavior changes, what reviewers should watch for. Not a per-file walkthrough.
- Then how it was verified and anything left open.
- Agents open PRs; humans merge.
