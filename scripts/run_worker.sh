#!/usr/bin/env bash
set -euo pipefail

# General-purpose Antigravity CLI worker for mechanical extraction/summarization tasks.
# Automatically selects an available model and cleans up its ephemeral CLI conversation session.
#
# Usage:
#   ./scripts/run_worker.sh "<prompt_or_url>" [--role worker|coordinator] [--model <id>] [--keep-session]

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <prompt_or_target> [--role worker|coordinator] [--model <id>] [--keep-session]" >&2
  exit 1
fi

TARGET="$1"
shift

ROLE="worker"
PREFER_MODEL="${WORKER_MODEL:-}"
KEEP_SESSION="false"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --role) ROLE="$2"; shift 2 ;;
    --model) PREFER_MODEL="$2"; shift 2 ;;
    --keep-session) KEEP_SESSION="true"; shift ;;
    *) echo "Unknown arg: $1" >&2; exit 1 ;;
  esac
done

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin"
# Force agy CLI to use file-based OAuth token storage (~/.gemini/antigravity-cli/antigravity-oauth-token)
# instead of GNOME Keyring, preventing token store conflicts with agy remote-control serve.
export SSH_CONNECTION="${SSH_CONNECTION:-127.0.0.1 0 127.0.0.1 22}"

MODEL="$(python3 "$REPO_DIR/scripts/resolve_model.py" --role "$ROLE" --prefer "$PREFER_MODEL")"
MODEL_ARGS=()
if [[ -n "$MODEL" ]]; then
  MODEL_ARGS=(--model "$MODEL")
fi

# If user passed a bare URL, build a standardized extraction prompt; otherwise run the given prompt directly.
if [[ "$TARGET" =~ ^https?:// ]]; then
  PROMPT="Fetch $TARGET using curl or python3 (handle HTML or PDF cleanly) and output ONLY a single valid JSON object (no markdown fences) with keys: id, title, source_origin (one of: Official Blog, arXiv, Hugging Face, alphaXiv, Top Venue, Newsletter), venue_name, status, date, url, tags (array), problem_or_topic, method_or_details, results_or_impact, limits_or_notes, alignment. Write summaries in Traditional Chinese based strictly on verified content from $TARGET; never fabricate metrics."
else
  PROMPT="$TARGET"
fi

cd "$REPO_DIR"
RAW_JSON="$("$HOME/.local/bin/agy" -p "$PROMPT" \
  "${MODEL_ARGS[@]}" \
  --output-format json \
  --dangerously-skip-permissions \
  --disable-slash-commands \
  --print-timeout 180s)"

python3 - "$RAW_JSON" "$KEEP_SESSION" <<'PY'
import json
import subprocess
import sys

raw = sys.argv[1]
keep = sys.argv[2] == "true"

obj = None
for ln in raw.splitlines():
    ln = ln.strip()
    if ln.startswith("{") and ln.endswith("}"):
        try:
            obj = json.loads(ln)
        except json.JSONDecodeError:
            pass

if obj is None:
    print(raw)
    sys.exit(1)

cid = obj.get("conversation_id", "")
if not keep and cid:
    subprocess.run(
        ["agy", "conversations", "clean", "-y", cid],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )

if obj.get("status") != "SUCCESS":
    sys.stderr.write(obj.get("error") or raw)
    sys.exit(1)

print(obj.get("response", "").strip())
PY
