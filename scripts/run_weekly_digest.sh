#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOG_DIR="$REPO_DIR/logs"
mkdir -p "$LOG_DIR"
WEEK_ID="$(date +%G-W%V)"
LOG_FILE="$LOG_DIR/weekly-$WEEK_ID.log"

export PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin"
AGY_MODEL="${AGY_MODEL:-claude-opus-4-6-thinking}"

{
  echo "[$(date -Iseconds)] Starting daily-ai-info-hub weekly synthesis ($WEEK_ID, model=$AGY_MODEL)..."
  cd "$REPO_DIR"

  "$HOME/.local/bin/agy" -p \
    "Read AGENTS.md, config/WEEKLY_REVIEW.md, config/RESEARCH_PROFILE.md, and the past 7 days of runs/*/briefing.md and runs/*/daily_ai_info_hub.html. Synthesize this week's highlights per config/WEEKLY_REVIEW.md (including source_breakdown and venue_breakdown) and write runs/weekly-$WEEK_ID/weekly_digest.md and runs/weekly-$WEEK_ID/weekly_digest.json (strictly sanitized, Traditional Chinese)." \
    --model "$AGY_MODEL" \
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
