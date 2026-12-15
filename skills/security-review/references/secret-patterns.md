# Secret patterns

**Block:** everything in `secret-patterns.txt` (GitHub tokens, Anthropic/OpenAI-style keys, AWS key IDs, Slack tokens, private keys, JWTs, URLs with credentials).

**Warn and ask:** `.env` files (except `.env.example`), `*.pem`, `*.key`, `id_rsa*`, `*.pat`; assignments like `password = "..."` or `api_key: "..."` with 8+ character values; long hex strings in suspicious variables; anything under `secrets/`, `creds/`, `private/`.

**Never commit these paths:** the host's secrets directory, `~/.ssh/`, `~/.aws/credentials`.

**False positives:** documented example keys (`AKIAIOSFODNN7EXAMPLE`, `sk-test-...`), public keys (`ssh-rsa AAAA...`, `BEGIN PUBLIC KEY`), commit SHAs and checksums. When unsure, ask.

**Reporting:** length and prefix only ("51 chars, starts with `sk-ant-`"). Never the value.
