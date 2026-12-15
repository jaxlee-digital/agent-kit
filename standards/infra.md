# Infra: self-hosting patterns

Lessons from running a home server with rootless Podman, a reverse proxy and Cloudflare. Procedure: `skills/selfhost-service`. Docs: `docs.md`.

## Containers
- **Rootless Podman quadlets** under systemd user units. Boring, restartable, logged by journald.
- **Narrow, read-only mounts.** Mount only the directory a service needs, `:ro` where it only reads, `:Z` for SELinux.
- **Stale mounts are silent.** If the underlying mount (a USB drive, a network share) drops and comes back, containers keep a dead or empty view and serve errors or empty folders. Fix: restart the container. Prevent: a watchdog timer that checks each container can read its mount and restarts it if not; `x-systemd.automount` for removable drives; check the cable and power for the root cause.
- **Long-running processes started from an agent's shell** can die when that shell session ends. Wrap them: `systemd-run --user --unit=<name> --collect <command>`.
- **SELinux labels:** files written by some tools get a label containers can't read. `chcon --reference=<known-good-file> <file>`.
- **One-shot jobs stay one-shot.** Don't leave a service running for something that was supposed to happen once.
- **Fewer moving parts.** Prefer the purpose-built tool; skip components in maintenance mode.

## Network exposure
- **Bind to `127.0.0.1`** (plus the private network address only if remote admin is needed). Verify the real binding with `ss -ltnp`; docs drift.
- **Firewall zones:** LAN closed by default; the private network interface (Tailscale) trusted.
- **Remote access through a private network or a tunnel,** not port forwarding. A router reset can silently wipe port forwards and take everything offline.
- **Every DNS record that points home is proxied.** One "DNS only" record publishes the home IP.
- **Public paths are minimal:** one method and path per need, everything else 404, body size capped.

## Health and outages
- **Services stop quietly.** Give each one a health endpoint and check it from somewhere that isn't the same box.
- **Decide what happens when the home server is down:** static site stays up elsewhere; images cached at the edge; forms degrade to a message instead of an error.
- **Alerts go somewhere a human sees,** not only a log file.

## Automation and CI
- **Jobs that shouldn't depend on home uptime run in CI** (scheduled GitHub Actions), not on a home timer.
- **Write only when content changes.** No timestamp-only bot commits.
- **Standard library first** in CI scripts to avoid installs.
- **GitHub Pages:** pushes made with the workflow's own token may not trigger a Pages build; request one explicitly. Workflow permissions must allow writes.

## Accounts and APIs
- **OAuth apps in "testing" mode can expire tokens within days.** Use the provider's production or internal mode for long-lived access.
- **A granted scope isn't an enabled API.** Some providers need the API switched on separately (403 "not configured").
- **Pasting into terminals:** bracketed-paste mode can wrap a paste in invisible escape codes and corrupt URLs or tokens. Paste into a plain prompt, or check length.
- **Leave optional contact fields empty** rather than putting a personal email in config.
- **Tools that store tokens in plaintext:** directory mode 700, and revisit if the data leaves the box.

## Agent limits on infra
- **Config owned by a running service:** change it through the service's own admin path, never by editing files underneath it.
- **Owner-only actions** (service restarts, plugin installs, anything the runtime gates on owner authority) go back to the owner with the exact command. Never work around the gate.
- **Commands needing sudo:** prepare and validate the change, then hand the owner the exact commands.
