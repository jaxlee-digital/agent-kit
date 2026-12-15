# Agent access

**Agents never get the owner's keys.** Each agent works under its own identity, with credentials scoped to one job, and the owner keeps everything else.

## Rules
1. **Separate identity.** The agent has its own accounts (for example its own GitHub account and email). Never the owner's logins, sessions, browser profile or password manager.
2. **One credential per job.** Scoped on four axes:
   - **Resources:** specific repos, one DNS zone, one mailbox. Never "all".
   - **Permissions:** the minimum. Read-only by default; write only where the job writes.
   - **Time:** an expiry date (30 to 90 days). Track it, because an expired key shows up as a mysterious failure.
   - **Network:** restrict where it can be sent when the platform supports it (allowed hosts, IP allowlists).
3. **Admin stays human.** Creating repos, changing billing, managing members, deleting resources, rotating other keys: the owner does it, and the agent provides the exact steps. Don't grant admin scopes to save a click.
4. **The owner creates the credential.** The agent specifies the scopes and the click path; the owner issues it.
5. **Secrets out of reach of the prompt.** Stored in a secrets broker or a private directory (mode 600). Prefer tools that inject the secret into requests to allowed hosts so the model never sees the value. Never pasted into chat.
6. **Prove the scope.** After issuing: a positive test (it does the job) and a negative test (it's refused outside the scope).
7. **Document every credential:** what it can do, where it lives, when it expires, how to revoke it (`templates/infra-readme.md`).
8. **Rotate** on schedule, and immediately on any suspicion. Revoke when the job ends.
9. **Spend caps** on any paid API key.

## Model and runtime restrictions
- **Untrusted content gets no tools.** A model reading web pages, email or uploads can't run commands or write files (`security.md`).
- **Weaker or local models get the least access.** No web plus tools together.
- **Sandbox execution** where the runtime allows it; limit outbound network for jobs that don't need it.
- **Approval gates** for anything external, destructive, financial or public (`agent-permissions.md`).
- **Runtime owner gates are respected,** never routed around with shell commands.

## Examples
| Service | Scope for an agent |
|---|---|
| GitHub | Fine-grained token on the agent's account; selected repos only; Contents and Pull requests read/write, Metadata read; no Administration, no Workflows unless the job edits CI; 90-day expiry. Owner creates repos. |
| Cloudflare | One zone; DNS edit only. A separate token for cache rules if ever needed. Read-only token for audits. |
| Google | Narrowest OAuth scopes (`gmail.readonly`, `calendar.readonly`); app in production or internal mode. |
| LLM APIs | Per-project key with a monthly spend limit. |
| Local model servers | Bound to localhost or the private network; no tools for content jobs. |

Procedure: `skills/scoped-credentials`.
