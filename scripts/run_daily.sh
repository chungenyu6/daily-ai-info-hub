#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOG_DIR="$REPO_DIR/logs"
mkdir -p "$LOG_DIR"
TODAY="$(date +%F)"
LOG_FILE="$LOG_DIR/daily-$TODAY.log"

export PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin"
AGY_MODEL="${AGY_MODEL:-claude-opus-4-6-thinking}"

{
  echo "[$(date -Iseconds)] Starting daily-ai-info-hub daily run (model=$AGY_MODEL)..."
  cd "$REPO_DIR"

  "$HOME/.local/bin/agy" -p \
    "Read AGENTS.md, config/AOS.md, config/*, and state/dedup_index.jsonl. Follow AGENTS.md + config/AOS.md (use scripts/run_opus_worker.sh for deep paper extraction if needed, collect 1-2 relevant 2026/2027 Top Venue papers alongside fresh preprints, and record source_origin + venue_name on every paper) to produce runs/$TODAY/{daily_ai_info_hub.html,briefing.md,coverage.csv,audit.md} and update state/dedup_index.jsonl." \
    --model "$AGY_MODEL" \
    --dangerously-skip-permissions \
    --print-timeout 900s

  python3 "$REPO_DIR/scripts/check_health.py"
  python3 "$REPO_DIR/scripts/build_portal.py"
  python3 "$REPO_DIR/scripts/validate.py"

  if [[ -n "$(git status --porcelain)" ]]; then
    git add -A
    git commit -m "run: daily delta $TODAY"
    echo "[$(date -Iseconds)] Committed daily delta $TODAY locally."
  else
    echo "[$(date -Iseconds)] No repository changes to commit."
  fi

  if git remote get-url origin >/dev/null 2>&1; then
    if GIT_TERMINAL_PROMPT=0 git ls-remote origin >/dev/null 2>&1; then
      git push origin main
      echo "[$(date -Iseconds)] Pushed to origin/main (GitHub Pages)."
    else
      echo "[$(date -Iseconds)] Remote origin configured but repo not reachable/created yet; skipped push."
    fi
  fi

  echo "[$(date -Iseconds)] Finished daily-ai-info-hub daily run."
} >>"$LOG_FILE" 2>&1
