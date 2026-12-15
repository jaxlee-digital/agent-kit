# Profile overlay

Skills in this kit are generic. Anything personal lives in a **profile directory outside this repo**, in private storage the owner controls.

The agent finds it through its host's instructions (for example a workspace `AGENTS.md` line: "agent-kit profile: `<path>`").

## Expected files

| File | Used by | Contents |
|---|---|---|
| `voice.md` | voice-review | Who the owner is, voice traits, 3 to 6 real writing samples |
| `scrub-terms.md` | privacy-scrub | Family first names, town, ISP, internal hostnames to catch |
| `hosts.md` | voice-review, code-review | Model host URLs, which models to use for drafting and review |
| `repos.md` | git-safe-commit | Git identities, credential helper paths, which repos are public |

Missing file: the skill asks the owner instead of guessing.

See `example/` for the shape of each file with placeholder values.
