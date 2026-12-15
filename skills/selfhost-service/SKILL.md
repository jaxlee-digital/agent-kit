---
name: selfhost-service
description: "Use when deploying a self-hosted service: rootless Podman quadlet, localhost ports, private secrets, optional Caddy + Cloudflare path, infra doc."
metadata:
  last_verified: "2026-12-15"
  origin: "Nova workshop skill selfhost-podman-caddy-service"
---

# Self-host a service

Patterns and known failure modes: `standards/infra.md`. Credentials for the service: `skills/scoped-credentials`.

1. **Inspect first.** Read the existing quadlet (`~/.config/containers/systemd/<svc>.container`), env files and infra doc. Back up anything you edit as `<file>.bak-YYYY-MM-DD`.
2. **Use the standard image** the project documents. Prefer one already pulled. Record the version.
3. **Ports on `127.0.0.1`** (and the private-network IP if remote admin is needed). Never `0.0.0.0`. Check with `ss -ltnp`.
4. **Rootless data dirs:** before first start, `podman unshare chown -R <uid>:<gid> <data-dir>` to the container's user, or it fails with EACCES.
5. **Start and verify:** `systemctl --user daemon-reload && systemctl --user restart <svc>`, `journalctl --user -u <svc> -n 50`, then curl the health endpoint.
6. **Secrets** in the host's private secrets directory, mode 600. Never in chat. To check a value the owner pasted, compare length and format, never print it. Re-run `chmod 600` after edits.
7. **Public path (only if needed):** in the Caddyfile, expose only the needed method and path, `respond 404` for everything else, cap the body size. `caddy validate`. Hand the owner the exact sudo commands to apply and reload.
8. **DNS:** a proxied Cloudflare record matching the existing ones. Ask before creating it.
9. **Document it** (`templates/infra-readme.md`, `skills/document-infra`) in the same change, including what's still blocked.
