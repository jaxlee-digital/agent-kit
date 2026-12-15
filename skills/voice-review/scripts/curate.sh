#!/usr/bin/env bash
# Usage: VOICE=<voice.md> [OLLAMA_HOST=url] [MODEL=name] curate.sh <input.md> [output.md]
# Rewrites prose in the owner's voice with a local Ollama model, then runs factcheck.py.
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
IN="$1"; OUT="${2:-${IN%.md}.curated.md}"
MODEL="${MODEL:-gemma4:31b}"
HOST="${OLLAMA_HOST:-http://127.0.0.1:11434}"
: "${VOICE:?set VOICE to the profile voice.md}"
python3 - "$MODEL" "$IN" "$HOST" "$DIR/../voice-prompt.md" "$VOICE" > "$OUT" <<'PY'
import sys,json,urllib.request
m,inp,h,pf,vf=sys.argv[1:]
sysmsg=open(pf).read()+"\n"+open(vf).read()+("\n/no_think" if m.startswith("qwen3:") else "")
# keep_alive 5m: never pin the model in memory. num_ctx 12288: ~3k-word post without inflating memory.
body={"model":m,"stream":False,"keep_alive":"5m","options":{"temperature":0.4,"num_ctx":12288},
 "messages":[{"role":"system","content":sysmsg},{"role":"user","content":open(inp).read()}]}
if not m.startswith(("qwen3:","gpt-oss")): body["think"]=False
r=urllib.request.urlopen(urllib.request.Request(h+"/api/chat",json.dumps(body).encode(),{"Content-Type":"application/json"}),timeout=900)
t=json.load(r)["message"]["content"].strip()
if t.startswith("```"): t=t.split("\n",1)[1].rsplit("```",1)[0]
print(t)
PY
echo "curated -> $OUT (model: $MODEL)" >&2
python3 "$DIR/factcheck.py" "$IN" "$OUT"
