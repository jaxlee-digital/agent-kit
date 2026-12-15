---
name: privacy-scrub
description: "Use before publishing anything public (posts, pages, screenshots, photos, public repos). Finds IPs, hostnames, names, addresses, ISP, keys."
metadata:
  last_verified: "2026-12-15"
  origin: "Nova workshop skill blog-post-privacy-scrub"
  allow_private_examples: true
---

# Privacy scrub

## Never in public content
- IP addresses (home public IP, LAN, tailnet). Loopback and `0.0.0.0` in config examples are fine.
- Internal hostnames for private services (`*.ts.net`, machine names).
- Kids' names in technical posts ("my kid"). Family posts the owner wrote on purpose are the owner's call.
- ISP or router brand ("ISP router").
- Keys, tokens, personal emails, street addresses.

Names and terms specific to the owner: profile `scrub-terms.md`. Missing: ask.

## Procedure
1. **Collect the targets** plus companion posts on the same topic. Leaks repeat.
2. **Grep** each file, filling the terms from the profile:
   ~~~bash
   grep -n -i -E '\b([0-9]{1,3}\.){3}[0-9]{1,3}\b|ts\.net|@[a-z0-9-]+\.(com|net|org)|api[_-]?key|token|<names>|<isp>|<town>' FILE
   ~~~
   Re-run until only intentional matches remain.
3. **Replace, don't just delete.** Placeholders (`<tailnet-ip>`), "my kid", "ISP router", generic wording. Keep diagrams accurate.
4. **Images:** look at every screenshot and photo for on-screen city names, IPs, hostnames, status lines and faces. Blur them. Strip EXIF/GPS (`magick in.jpg -strip out.jpg`). Check the result by viewing it.
5. **Exposure report,** one line per finding:
   - Live already? Since when (`git log -S'<value>' --oneline`)?
   - In public history? Prefer mitigation (proxy, rotation) over history rewrites once it has been public a while.
   - Local-only drafts are not leaks.
6. **Don't push.** Show the diff, keep unrelated changes out, wait for the owner's approval.
