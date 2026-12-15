---
name: ollama-bakeoff
description: "Use when comparing several Ollama models on a shared box: one model at a time, unload between runs, so memory never stacks up and crashes it."
metadata:
  last_verified: "2026-12-15"
  origin: "Nova workshop skill ollama-model-bakeoff, crash of 2026-12-14"
---

# Ollama bake-off

Large models stack in memory when a server keeps models loaded and allows several at once. Loading them back to back has crashed a large shared box.

1. **Check what's loaded:** `curl -s $OLLAMA_HOST/api/ps`. Add up sizes. A 120B-class model (about 65 GB) plus another large one can be enough to crash it.
2. **One model at a time.** Send `"keep_alive": 0` with each test (or unload with an empty prompt) and confirm `/api/ps` is empty before the next.
3. **Small context:** `num_ctx` only as large as the input needs (12288 covers about 3k words).
4. **Ask before** any model over about 60 GB.
5. **Stop on any crash or error** and check with the owner before loading anything else.
6. **Score** on real inputs, two at least: facts kept, format untouched, no invented content, style match, speed. Save outputs side by side.
7. **Hand-off script:** short `keep_alive` (for example `"5m"`) and explicit `num_ctx` so production runs never pin the model.
8. Suggest server settings (`OLLAMA_MAX_LOADED_MODELS=1`) to the owner; don't change the server yourself.
