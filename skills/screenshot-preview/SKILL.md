---
name: screenshot-preview
description: "Use before asking approval for any visual web change, and after deploys: desktop, tablet and phone screenshots plus a vision self-check."
metadata:
  last_verified: "2026-12-15"
  origin: "Nova workspace skill jekyll-screenshot-preview"
---

# Screenshot preview

## Rules
- **All three viewports for any visual change.** Phones are where things break.
- Pre-push shots come from the local preview, not the live site.
- Run the vision check before sending. Don't make the owner find obvious breakage.
- Delete the images after approval.

| Label | Size |
|---|---|
| desktop | 1280x900 |
| tablet | 820x1180 |
| mobile | 390x844 |

## Shoot
~~~bash
OUT=/tmp/shots; mkdir -p $OUT; chmod 777 $OUT; URL_BASE=http://127.0.0.1:4000
shoot() { for vp in desktop:1280,900 tablet:820,1180 mobile:390,844; do
  podman run --rm --network host --user 0:0 -v $OUT:/out:Z docker.io/zenika/alpine-chrome --no-sandbox \
    --disable-gpu --disable-dev-shm-usage --virtual-time-budget=3000 --hide-scrollbars \
    --window-size="${vp#*:}" --screenshot="/out/$2-${vp%%:*}.png" "$URL_BASE$1"; done; }
shoot / home; shoot /some/page/ page
~~~
No preview server running? Build the site, then serve `_site` with `python3 -m http.server 4000 --bind 127.0.0.1`.

Pick pages by what the change could affect: a shared include means every layout using it; a new post means just that post; nav or footer means home plus one inner page.

## Vision self-check
Send all three images of a page to a vision model (or look yourself) with: layout integrity, navigation, readability and contrast, images, phone issues (horizontal scroll, hero too tall, call to action below the fold). Output per viewport, then `ship` or `fix-before-sending`. Verify flags on the real page; vision models misread. Tell the owner in one line what the check found.

## Phone checks
Nav visible, no horizontal scroll, body text 16 px or more, targets at least 24 px (aim 44), primary action reachable. These overlap accessibility; run `skills/accessibility-review` for UI changes.

## Send
Group by page, desktop then tablet then mobile.
