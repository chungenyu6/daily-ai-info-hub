#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOG_DIR="$REPO_DIR/logs"
mkdir -p "$LOG_DIR"
WEEK_ID="$(date +%G-W%V)"
LOG_FILE="$LOG_DIR/weekly-$WEEK_ID.log"

export PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin"
# Force agy CLI to use file-based OAuth token storage (~/.gemini/antigravity-cli/antigravity-oauth-token)
# instead of GNOME Keyring, preventing token store conflicts with agy remote-control serve.
export SSH_CONNECTION="${SSH_CONNECTION:-127.0.0.1 0 127.0.0.1 22}"
AGY_MODEL="$(python3 "$REPO_DIR/scripts/resolve_model.py" --role coordinator --prefer "${AGY_MODEL:-}")"
MODEL_ARGS=()
if [[ -n "$AGY_MODEL" ]]; then
  MODEL_ARGS=(--model "$AGY_MODEL")
fi

{
  echo "[$(date -Iseconds)] Starting daily-ai-info-hub weekly synthesis ($WEEK_ID, model=${AGY_MODEL:-default})..."
  cd "$REPO_DIR"

  "$HOME/.local/bin/agy" -p \
    "Read AGENTS.md, config/AOS.md, config/WEEKLY_REVIEW.md, config/RESEARCH_PROFILE.md, and the past 7 days of runs/*/briefing.md and runs/*/daily_ai_info_hub.html. Fan out per-day summarization across parallel workers (invoke_subagent or scripts/run_workers_batch.py), then synthesize this week's highlights per config/WEEKLY_REVIEW.md (including source_breakdown and venue_breakdown) and write runs/weekly-$WEEK_ID/weekly_digest.md and runs/weekly-$WEEK_ID/weekly_digest.json (strictly sanitized, Traditional Chinese)." \
    "${MODEL_ARGS[@]}" \
    --dangerously-skip-permissions \
    --print-timeout 900s

  python3 "$REPO_DIR/scripts/check_health.py"
  python3 "$REPO_DIR/scripts/build_portal.py"
  python3 "$REPO_DIR/scripts/validate.py"

  if [[ -n "$(git status --porcelain)" ]]; then
    git add -A
    git commit -m "digest: weekly synthesis $WEEK_ID"
    echo "[$(date -Iseconds)] Committed weekly synthesis $WEEK_ID locally."
  fi

  if git remote get-url origin >/dev/null 2>&1; then
    if GIT_TERMINAL_PROMPT=0 git ls-remote origin >/dev/null 2>&1; then
      git push origin main
      echo "[$(date -Iseconds)] Pushed weekly synthesis $WEEK_ID to origin/main."
    fi
  fi

  echo "[$(date -Iseconds)] Finished weekly synthesis ($WEEK_ID)."
} >>"$LOG_FILE" 2>&1
