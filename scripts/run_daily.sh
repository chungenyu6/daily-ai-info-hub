#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOG_DIR="$REPO_DIR/logs"
mkdir -p "$LOG_DIR"
TODAY="$(date +%F)"
LOG_FILE="$LOG_DIR/daily-$TODAY.log"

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
  echo "[$(date -Iseconds)] Starting daily-ai-info-hub daily run (model=${AGY_MODEL:-default})..."
  cd "$REPO_DIR"

  python3 "$REPO_DIR/scripts/run_scheduled_agy.py" \
    "${MODEL_ARGS[@]}" \
    --timeout 900s \
    --prompt "Read AGENTS.md, config/AOS.md, config/*, and state/dedup_index.jsonl. Follow AGENTS.md + config/AOS.md + config/RESEARCH_PROFILE.md: fan out ALL mechanical reading/extraction tasks across 4+ parallel workers (Gmail newsletters; Frontier Lab research blogs incl. HF/BAIR/Ai2; Cloud; IEEE Spectrum Robotics & DJI Enterprise RSS + US/China robotics leaders; Hacker News >=200pts top 1-3 AI/Agent/Robotics/RSI trends; streamlined US/Taiwan defense capped at max 1-2 UAV/autonomy items placed LAST in 國防與徵案動態; preprints via alphaXiv MCP when enabled prioritizing Track A RSI, Multi-Agent Systems/Agent Swarms, AI Reliability & UAV/Robotics; and 1-2 relevant 2026/2027 Top Venue papers). Put Frontier Lab technical posts in Frontier Lab Research (#1) and commercial/SAR UAV & robotics in UAV / Robotics（商用／搜救／自主） (#3). Keep papers ONLY in radar_papers (NEVER in briefing_items), record source_origin + venue_name on every paper, write runs/$TODAY/{run_data.json,briefing.md,coverage.csv,audit.md} plus update state/dedup_index.jsonl, and run python3 scripts/build_daily_dashboard.py --date $TODAY to generate runs/$TODAY/daily_ai_info_hub.html."

  if [[ -f "$REPO_DIR/runs/$TODAY/run_data.json" ]]; then
    python3 "$REPO_DIR/scripts/build_daily_dashboard.py" --date "$TODAY"
  fi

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
