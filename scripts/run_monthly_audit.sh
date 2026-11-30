#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOG_DIR="$REPO_DIR/logs"
mkdir -p "$LOG_DIR"
MONTH="$(date +%Y-%m)"
LOG_FILE="$LOG_DIR/monthly-$MONTH.log"

export PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin"

{
  echo "[$(date -Iseconds)] Starting daily-ai-info-hub monthly 28th audit ($MONTH)..."
  cd "$REPO_DIR"

  "$HOME/.local/bin/agy" -p \
    "Read AGENTS.md, config/MONTHLY_REVIEW.md, config/*, state/dedup_index.jsonl, and all runs/*/briefing.md and runs/*/coverage.csv from the past month. Generate the Traditional Chinese monthly review report under runs/monthly-$MONTH/ without modifying config/ files, run python3 scripts/build_portal.py, and run python3 scripts/validate.py." \
    --dangerously-skip-permissions \
    --print-timeout 900s

  python3 "$REPO_DIR/scripts/build_portal.py"
  python3 "$REPO_DIR/scripts/validate.py"
  python3 "$REPO_DIR/scripts/package_monthly.py" --month "$MONTH"

  if [[ -n "$(git status --porcelain)" ]]; then
    git add -A
    git commit -m "audit: monthly review $MONTH"
    echo "[$(date -Iseconds)] Committed monthly review $MONTH locally."
  fi

  if git remote get-url origin >/dev/null 2>&1; then
    if GIT_TERMINAL_PROMPT=0 git ls-remote origin >/dev/null 2>&1; then
      git push origin main
      echo "[$(date -Iseconds)] Pushed monthly audit $MONTH to origin/main."
    fi
  fi

  echo "[$(date -Iseconds)] Finished monthly audit & archive bundle ($MONTH)."
} >>"$LOG_FILE" 2>&1
