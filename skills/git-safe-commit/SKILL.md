---
name: git-safe-commit
description: "Use for every git commit or push, especially nested repos and public remotes: right repo and identity, scoped staging, security review, never force."
metadata:
  last_verified: "2026-12-15"
  origin: "Nova workspace skill git-safe-commit"
---

# Git safe commit

Follows `standards/git.md`.

## Procedure
1. **Target the repo explicitly:** `git -C <absolute-path>` on every command. Shells in agent tools often don't keep `cd` between calls, and nested repos make that silently stage the wrong files. Check `git -C <repo> rev-parse --show-toplevel` prints the repo you expect.
2. **Right remote and identity:** `git -C <repo> remote -v`, current branch, per-repo `user.email` and credential helper (profile `repos.md`). Wrong: stop and fix first.
3. **Stage only what belongs:** `git -C <repo> add <files>`. Never `add -A` in a repo with unrelated local edits. Review `git diff --cached` line by line.
4. **Security review** (`skills/security-review`) on the staged diff. A hit blocks.
5. **Message:** `<type>: <imperative summary>`, 72 characters or less, optional body for why.
6. **Commit**, then `pull --rebase` (stash unrelated work first, pop after), then **push**.
7. **Verify:** `git status -sb` shows no ahead/behind. For deploys, check the live result.

## Never without explicit approval
Force-push, `reset --hard` on a pushed branch, global `credential.helper` or `user.email`, credentials in a URL.

## Push fails on credentials
Set the per-repo helper or use SSH. Don't paste tokens into URLs; they end up in history and the reflog.
