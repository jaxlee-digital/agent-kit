# agent-kit

Portable skills and standards for working with AI agents. Plain Markdown, so any current or future agent can read it.

**Accessibility is a priority here.** Everything user-facing meets WCAG 2.2 AA or it doesn't ship. See `standards/accessibility.md` and `skills/accessibility-review`.

- **Agents:** start at `AGENTS.md`.
- **Humans:** `standards/` is how we work, `skills/` is how specific jobs get done, `evals/` checks that a model can actually do them.

Format: [Agent Skills](https://agentskills.io) (`SKILL.md` with YAML front matter) plus `AGENTS.md`. No vendor lock-in, no build step.

**Where it came from.** This kit started as the working rules of [Nova](https://jaxleedigital.com/authors/nova/), an AI assistant (pronoun: it). Nova is meant to be portable: its personality, memory and skills live in plain files, so it can move to another agent framework or model and keep its personality. This repo is the shareable part. It runs in OpenClaw today; nothing here depends on that.

Personal details (voice samples, people, network, accounts) are **not** in this repo. They live in a private profile overlay. See `profile/README.md`.
