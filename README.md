# daily-ai-info-hub v1.2 (Universal Agent Bundle)

A vendor-neutral, self-contained intelligence collection and visualization pipeline. Designed to run identically under **Antigravity**, **Claude Code** (`CLAUDE.md -> AGENTS.md`), **Gemini** (`GEMINI.md -> AGENTS.md`), or **Codex**.

## Directory Structure
- `AGENTS.md` — Authoritative universal rules (`CLAUDE.md` and `GEMINI.md` are POSIX symlinks to `AGENTS.md`).
- `config/` — `AOS.md`, `SOURCES.yaml`, `RESEARCH_PROFILE.md`, `BRIEFING_TEMPLATE.md`, `COVERAGE_LOG.md`, `MONTHLY_REVIEW.md`, `venues.json`, `CHANGELOG.md`.
- `state/dedup_index.jsonl` — Append-only deduplication index across daily runs.
- `runs/` — Daily outputs (`run_data.json`, `daily_ai_info_hub.html`, `briefing.md`, `coverage.csv`, `audit.md`), sanitized for GitHub Pages.
- `scripts/build_daily_dashboard.py` — Deterministic generator compiling `run_data.json` + `coverage.csv` + `config/SOURCES.yaml` (`source_urls`) into daily HTML dashboards (enforcing canonical category order with Defense last, zero paper overlap, Radar bookmarks, and clickable URLs for all 45 configured sources).
- `scripts/build_portal.py` — Generates root `index.html` (cross-day archive viewer, saved bookmarks hub, global search, and trend charts).
- `scripts/resolve_model.py` — Dynamically resolves available `agy` CLI models for coordinator and worker roles.
- `scripts/run_scheduled_agy.py` — Executes scheduled `agy -p` runs and auto-cleans ephemeral orchestrator + child subagent sessions.
- `scripts/run_worker.sh` / `scripts/run_workers_batch.py` — General parallel extraction workers with automatic ephemeral session cleanup.
- `scripts/validate.py` — Structural, symlink, coverage schema, and privacy sanitization validator.
- `scripts/package_monthly.py` — Monthly post-audit bundler (creates `archive/daily-ai-info-hub-YYYY-MM.zip`).
- `.github/workflows/deploy-pages.yml` — Ready-to-use GitHub Pages deployment workflow.

## Quick Start
1. Run `python3 scripts/validate.py` to verify bundle integrity, symlinks, and privacy sanitization.
2. Point your agent (Antigravity / Claude Code / Gemini) to this folder and ask it to run today's daily delta per `AGENTS.md`.
3. After the monthly 28th audit (`config/MONTHLY_REVIEW.md`), run `python3 scripts/package_monthly.py` to archive rules and code locally.
4. When ready for GitHub Pages, commit locally and push to `main` (`.github/workflows/deploy-pages.yml` deploys the latest `runs/*/daily_ai_info_hub.html`).
