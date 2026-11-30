#!/usr/bin/env bash
set -euo pipefail

# Dedicated Antigravity CLI worker using Claude Opus 4.6 (Thinking) for deep paper extraction.
# Usage: ./scripts/run_opus_worker.sh "<paper_url_or_pdf_url>"

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <paper_url_or_pdf_url>" >&2
  exit 1
fi

PAPER_URL="$1"
REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WORKER_MODEL="${OPUS_WORKER_MODEL:-claude-opus-4-6-thinking}"

cd "$REPO_DIR"
exec "$HOME/.local/bin/agy" -p \
  "Fetch $PAPER_URL using curl or python3 (handle HTML or PDF text cleanly) and output ONLY a single valid JSON object (no markdown fences) with keys: id, title, source_origin (one of: arXiv, Hugging Face, alphaXiv, Top Venue), venue_name (e.g. ACL 2026, ICML 2026, UAI 2026, arXiv), status (Peer-reviewed, Workshop, Preprint, Open Source), date, url, tags (array), problem, method, results, limits, alignment. Write problem, method, results, limits, alignment in Traditional Chinese based strictly on verified content from $PAPER_URL; never fabricate unverified metrics." \
  --model "$WORKER_MODEL" \
  --dangerously-skip-permissions \
  --disable-slash-commands \
  --print-timeout 180s
