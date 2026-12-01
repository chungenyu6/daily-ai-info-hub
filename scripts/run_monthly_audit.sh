#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOG_DIR="$REPO_DIR/logs"
mkdir -p "$LOG_DIR"
MONTH="$(date +%Y-%m)"
LOG_FILE="$LOG_DIR/monthly-$MONTH.log"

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
  echo "[$(date -Iseconds)] Starting daily-ai-info-hub monthly 28th audit ($MONTH, model=${AGY_MODEL:-default})..."
  cd "$REPO_DIR"

  mkdir -p "$REPO_DIR/runs/monthly-$MONTH"
  python3 "$REPO_DIR/scripts/privacy_audit.py" --markdown --out "$REPO_DIR/runs/monthly-$MONTH/privacy_audit.md"

  "$HOME/.local/bin/agy" -p \
    "Read AGENTS.md, config/AOS.md, config/MONTHLY_REVIEW.md, config/*, state/dedup_index.jsonl, runs/monthly-$MONTH/privacy_audit.md, and all runs/*/briefing.md and runs/*/coverage.csv from the past month. Fan out weekly log summarization across parallel workers (invoke_subagent or scripts/run_workers_batch.py), then generate the Traditional Chinese monthly review report under runs/monthly-$MONTH/ (including the privacy double-check summary) without modifying config/ files." \
    "${MODEL_ARGS[@]}" \
    --dangerously-skip-permissions \
    --print-timeout 900s

  python3 "$REPO_DIR/scripts/check_health.py"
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
