---
name: voice-review
description: "Use for any prose going public under the owner's name: local model rewrites in their voice, script checks facts, agent fact-checks before review."
metadata:
  last_verified: "2026-12-15"
  origin: "Nova workspace skill jaxlee-curator (built and bake-off tested 2026-12-14)"
---

# Voice review

Strong models write accurate drafts in their own voice. This skill keeps the facts and swaps the voice.

~~~
agent draft (facts, structure, links)
   │
   ▼  scripts/curate.sh   local model, no tools, no web
curated draft
   │
   ▼  scripts/factcheck.py + agent read-through
   │
   ▼  grammar pass (agent, last)
owner review → publish
~~~

## Setup
- **Voice:** profile `voice.md` (traits plus 3 to 6 real samples). The script builds the prompt from `voice-prompt.md` plus that file.
- **Host and model:** `OLLAMA_HOST` (default `http://127.0.0.1:11434`), `MODEL` (default `gemma4:31b`). Profile `hosts.md` has the owner's values.

## Run
~~~bash
VOICE=<profile>/voice.md OLLAMA_HOST=<url> scripts/curate.sh drafts/post.md   # writes drafts/post.curated.md, then fact-checks
python3 scripts/factcheck.py drafts/post.md drafts/post.curated.md            # fact-check only
~~~
About 1 to 2 minutes for 700 words. Run it in the background for long posts.

## Fact-check (required every time)
`factcheck.py` catches changed front matter, links, code, template tags, numbers, proper nouns, em dashes. It does **not** catch a sentence reworded into something false. So:
1. Read draft and curated side by side.
2. Every changed sentence must mean the same thing. Fix or revert.
3. Check every "I/me/my" means the owner. The agent is always named in the third person.
4. Quotes stay verbatim. Write sections built around a direct quote yourself and keep them out of the voice pass.
5. Keep the curator's wording otherwise. Fix facts only.
6. **Grammar pass (required, last):** read the final text for grammar, spelling, punctuation, agreement, tense, missing or doubled words and misspelled product names. Fix them. Rules: `standards/writing.md` "Grammar".
7. Tell the owner what you fixed or reverted, grammar fixes included.

## Rules
- **One model, one run at a time.** Never load several large models back to back on a shared box. A bake-off that did this exhausted memory and crashed the host. The script sets `keep_alive: 5m` and a modest context.
- The curator gets the draft text only. No tools, no web content.
- List every model that touched the copy in the post's disclosure.
- More real samples improve the voice more than prompt tweaks do.

## Choosing a model
Compare candidates on 2 real posts, one model at a time. Score: facts kept, links and numbers untouched, no em dashes, no invented lines, sounds like the samples. On 2026-12-14, `gemma4:31b` won; `qwen3:32b` sounded best but invented lines.
