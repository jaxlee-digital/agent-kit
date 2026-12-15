# Changelog

## 2026-12-15 (access and infra)
- `standards/agent-access.md`: agents never get the owner's keys; one scoped, expiring credential per job; admin stays human; model and runtime restrictions.
- `skills/scoped-credentials` with eval.
- `standards/infra.md`: self-hosting patterns and failure modes from the home-server docs (stale mounts, agent-shell process reaping, exposure, outages, CI, OAuth).

## 2026-12-15 (phase two)
- Migrated and generalized: jekyll-preview, screenshot-preview, selfhost-service, ollama-bakeoff, document-infra, handoff, backup-audit, exposure-audit. Each with an eval.

## 2026-12-15 (accessibility)
- Accessibility made an explicit priority and release gate: `standards/accessibility.md`, `skills/accessibility-review` (with checklist, common fixes, eval), called out in README and AGENTS.md, wired into code-review and the project AGENTS template.

## 2026-12-15 (later)
- From the owner's work practice (generalized, no employer specifics): `standards/agent-permissions.md`, `standards/code/css.md`, change discipline, dependency and supply-chain policy, lint-only-changed-code, JS house style, Rails layering and policy pattern, commit subject under ~60 chars, PR prose summaries, doc-update trigger, `templates/project-AGENTS.md`.

## 2026-12-15
- Created. Standards: writing, security, git, docs, code (general, Ruby/Rails, Python/CircuitPython, JavaScript).
- Pilot skills: security-review, privacy-scrub, voice-review, code-review, git-safe-commit. Each with an eval.
- `scripts/lint-skills.py` checks skill structure.
