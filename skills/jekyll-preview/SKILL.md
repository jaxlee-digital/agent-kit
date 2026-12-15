---
name: jekyll-preview
description: "Use to preview or test-build a Jekyll site locally: Podman on 127.0.0.1, no host Ruby. Catches Liquid and build errors before a push."
metadata:
  last_verified: "2026-12-15"
  origin: "Nova workspace skill jekyll-podman-preview"
---

# Jekyll preview in Podman

## Inputs
~~~bash
SITE_SLUG=mysite; SITE_PATH=/abs/path/to/site; PORT=4000; BASEURL=""; EXTRA_FLAGS=""   # e.g. --drafts
~~~

## Rules
- No host Ruby. The `ruby:3.2` image is the pinned runtime.
- Gems go in the repo's `vendor/bundle` (gitignored with `.bundle/`, `_site/`, `.jekyll-cache/`).
- Bind to `127.0.0.1` only. One container name per site.
- Stop the container when done.

## One-shot build (fast check before a push)
~~~bash
podman run --rm -v "$SITE_PATH":/srv/jekyll:Z -w /srv/jekyll docker.io/library/ruby:3.2 \
  bash -lc 'bundle install --quiet >/dev/null 2>&1; bundle exec jekyll build -d _site > /tmp/build.log 2>&1; echo BUILD_EXIT=$?; grep -E "Error|Liquid" /tmp/build.log | head'
~~~
Read the real error lines; a trailing pipe can hide the exit code.

## Serve
1. Once: `printf -- '---\nBUNDLE_PATH: "vendor/bundle"\n' > "$SITE_PATH/.bundle/config"`
2. Start:
   ~~~bash
   podman rm -f "$SITE_SLUG-preview" 2>/dev/null
   podman run -d --name "$SITE_SLUG-preview" --userns=keep-id -v "$SITE_PATH":/site:Z -w /site \
     -p "127.0.0.1:$PORT:4000" -e HOME=/tmp docker.io/library/ruby:3.2 \
     sh -c "bundle install --quiet && bundle exec jekyll serve --host 0.0.0.0 $EXTRA_FLAGS"
   ~~~
   If the agent's shell session kills child processes when it ends, wrap it: `systemd-run --user --unit=$SITE_SLUG-preview-run --collect podman run --rm ...` (no `-d`); stop with `systemctl --user stop $SITE_SLUG-preview-run`.
3. Wait for `Server running` in `podman logs` (60 to 90 s first run, then seconds). Fix any Liquid, SCSS or missing-asset errors before looking at pages.
4. Check: `curl -sI "http://localhost:$PORT$BASEURL/"`.
5. Stop: `podman rm -f "$SITE_SLUG-preview"`.

## SELinux
Files written by some editors get a label the container can't read (`Permission denied @ rb_sysopen`). Fix: `chcon --reference="$SITE_PATH/Gemfile" <file>`.

## Failure modes
- Port in use: another preview; `podman ps`.
- Old content: restart the container.
- 404s on every internal link: wrong `BASEURL` in the URL.
