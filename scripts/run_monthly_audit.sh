#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="/home/johnny/projects/daily-ai-info-hub"
LOG_DIR="$REPO_DIR/logs"
mkdir -p "$LOG_DIR"
TODAY="$(date +%F)"
MONTH="$(date +%Y-%m)"
LOG_FILE="$LOG_DIR/monthly-$MONTH.log"

export PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin"

{
  echo "[$(date -Iseconds)] Starting daily-ai-info-hub monthly 28th audit ($MONTH)..."
  cd "$REPO_DIR"

  "$HOME/.local/bin/agy" -p \
    "Read AGENTS.md, config/MONTHLY_REVIEW.md, config/*, state/dedup_index.jsonl, and all runs/*/briefing.md and runs/*/coverage.csv from the past month. Generate the Traditional Chinese monthly review report under runs/monthly-$MONTH/ without modifying config/ files, then run python3 scripts/validate.py." \
    --dangerously-skip-permissions \
    --print-timeout 900s

  python3 "$REPO_DIR/scripts/validate.py"
  python3 "$REPO_DIR/scripts/package_monthly.py" --month "$MONTH"

  if [[ -n "$(git status --porcelain)" ]]; then
    git add -A
    git commit -m "audit: monthly review $MONTH"
    echo "[$(date -Iseconds)] Committed monthly review $MONTH locally."
  fi

  echo "[$(date -Iseconds)] Finished monthly audit & archive bundle ($MONTH)."
} >>"$LOG_FILE" 2>&1
