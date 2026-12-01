# AGENTS.md — daily-ai-info-hub v1.4 (Universal Entry Point)

> **Authoritative Entry Point**: This file (`AGENTS.md`) is the single source of truth for any AI agent (Antigravity, Claude Code, Gemini, Codex, or CLI runner). `CLAUDE.md` and `GEMINI.md` are symlinks pointing to this file.

## 1. Core Execution Workflow
1. **Load Config & State First**: Read `AGENTS.md`, `config/AOS.md`, `config/SOURCES.yaml`, `config/RESEARCH_PROFILE.md`, `config/venues.json`, and `state/dedup_index.jsonl` before any search. Record the actual execution timestamp (`Cutoff`) and configuration version (`v1.4`).
2. **Subagent Fan-Out (Vendor-Neutral Pattern)**:
   - The **Coordinator** keeps its context clean by delegating raw source querying and structured paper extraction (`problem`, `method`, `results`, `limits`) to worker subagents:
     - **Worker 1 — Gmail Newsletters**: Query `Gmail personal`, filter out non-AI personal/legal/travel/job emails, extract all tech/finance items and public web URLs.
     - **Worker 2 — Defense & Gov Official (13 sites)**: Query `Anduril` through `NIST`, apply the kinetic-hardware Relevance Gate and `active_deadline_window_days`.
     - **Worker 3 — Tech & Cloud Official (9 sites)**: Query `OpenAI` through `Google Cloud` within 24h/7d windows.
     - **Worker 4 — Academic Core, Preprints & Top Venues (13 sources)**: Query recent preprints (`arXiv`, `alphaXiv`, `Hugging Face`) and 2026/2027 Top Venues (`OpenReview`, `PMLR`, `ACL Anthology`, `CVF`, proceedings); return compact structured JSON.
   - **Coordinator Synthesis**: The main model performs cross-source deduplication against `state/dedup_index.jsonl`, Track A/B relevance judgment, dashboard/briefing generation, and final verification. Also fan out per-day summarization to parallel workers during Weekly Synthesis (`config/WEEKLY_REVIEW.md`) and per-week summarization during Monthly Audits (`config/MONTHLY_REVIEW.md`).
   - *Runtime note*: Claude Code and Codex use their native subagent mechanisms; Antigravity-specific parallel CLI worker scripts (`scripts/run_worker.sh`, `scripts/run_workers_batch.py`, `scripts/resolve_model.py`) and session auto-cleanup rules are defined separately in `config/AOS.md`.
3. **Check Connectors & Degraded Mode**:
   - Query every scheduled source in `config/SOURCES.yaml` (36 registry units: 1 Gmail, 22 Official, 6 Academic Core, 7 Auxiliary).
   - **Never treat an unavailable connector as `success_empty`**: if Gmail MCP or any connector lacks auth/access, mark it `failed` in `coverage.csv` and render a **Degraded Banner** at the top of the HTML dashboard.
   - For `venues.json`, attempt live check of `conference_tracker.md` if GitHub is accessible; otherwise fall back to `config/venues.json` (`2026-11-01` snapshot) and mark the fallback explicitly.
4. **Source Curation & Relevance Gate**:
   - **Gmail Newsletters (24h, exclude LinkedIn)**: Already pre-curated tech/industry digests (`Marktechpost AI`, `Latent Space AINews`, `TLDR`, `TLDR AI`, `TLDR Founders`, `Turing Post`, `財報狗`). Extract **all** relevant tech/research items—never sample just 1 item per email.
   - **Official Websites (24h primary, 7d backfill)**: Apply a strict **Relevance Gate** on defense primes (`Lockheed Martin`, `RTX`, `AeroVironment`, `Anduril`, `Palantir`, `Shield AI`, `Skydio`) and gov labs (`DARPA`, `DIU`, `ARL`, `AFRL`, `DoD/CDAO`, `NIST`): keep ONLY announcements involving **AI/autonomy, UAV/UAS/UGV, ISR, sensor fusion, C2 AI, edge AI, or simulation/assurance**. Filter out pure kinetic hardware/missile procurement PR.
   - **Active Deadlines**: Items posted >7 days ago whose submission deadline is within `7 days` (`active_deadline_window_days: 7`) belong in a separate **Upcoming Deadlines** category, never mixed into 7d new releases.
5. **Two-Track Research Radar, Top Venues & Source Breakdown**:
   - **Track A — Core Research Alignment**: UAV/ISR/Remote Sensing/Edge AI/Robotics; AI Reliability/UQ/Calibration; Multi-Agent Reasoning/Collective Uncertainty/Adaptive Routing; Falsification/Stress Testing/Agent Safety.
   - **Track B — Overall AI Research & Industry Trends**: High-velocity preprints from `alphaXiv`, `Hugging Face Papers`, or newsletters.
   - **Soft Composition & Top Venues**: Target **4–8** papers/day (Track A ~60–75% / Track B ~25–40%). Freshness windows (`72h` arXiv / `72h` HF / `7d` alphaXiv) govern **preprints**, whereas **whitelisted Top Venues (`2026` & released `2027`)** are exempt from the 7d cutoff—aim to include **1–2 relevant Top Venue papers per day** (only if genuinely relevant to Track A and not yet in `dedup_index.jsonl`; skip if none qualify).
   - **Metadata & Breakdown**: Every paper must record `source_origin` (`arXiv` / `Hugging Face` / `alphaXiv` / `Top Venue`) and explicit `venue_name` (e.g., `ACL 2026`, `ICML 2026`, `UAI 2026`). Apply the `CUSP` tag **only** when a paper genuinely connects to CUSP.
6. **Deduplication & Verification**:
   - Check every candidate paper/URL against `state/dedup_index.jsonl` (delta-only reporting across days unless a preprint is formally accepted at a whitelisted venue).
   - Dereference embedded `arXiv` / `Hugging Face` links from newsletters to canonical pages.
   - Distinguish `Preprint`, `Workshop`, `Peer-reviewed`, `Open Source`, and `Unverified Community Discussion`. Never fabricate data, charts, or URLs.
7. **Output Split (Programmatic Dashboard, Hub Portal & Chat)**:
   - **No Paper Overlap Rule**: Academic preprints (`arXiv`, `alphaXiv`, `Hugging Face`) and conference papers (`Top Venue`) belong **exclusively** in `radar_papers` (`Research Radar`). Do **NOT** duplicate research papers into `briefing_items` (`今日增量總覽`); keep `briefing_items` focused on official announcements, AI reliability/safety/eng practice, cloud infra, industry/finance, and upcoming deadlines.
   - **Structured Data + Programmatic HTML (`scripts/build_daily_dashboard.py`)**: Write structured `runs/YYYY-MM-DD/run_data.json` and `runs/YYYY-MM-DD/coverage.csv`, then run `python3 scripts/build_daily_dashboard.py --date YYYY-MM-DD` to deterministically render `runs/YYYY-MM-DD/daily_ai_info_hub.html`. Never hand-code the full HTML file—the generator guarantees `☆ 收藏 / ★ 已收藏` buttons on both Briefing and Research Radar cards, source/Top Venue origin stats, and clickable canonical hyperlinks from `config/SOURCES.yaml` (`source_urls`) across all 36 rows of the Coverage table.
   - **Lightweight Text Archive (`runs/YYYY-MM-DD/briefing.md`, `coverage.csv`, `audit.md`)**: Kept for fast full-text search, `state/dedup_index.jsonl` updates, Weekly Synthesis (`config/WEEKLY_REVIEW.md`), and Monthly 28th Audit (`config/MONTHLY_REVIEW.md`).
   - **Portal Homepage & Health (`index.html`, `state/system_alerts.json`)**: Run `python3 scripts/check_health.py` and `python3 scripts/build_portal.py` so the Hub homepage shows cross-day archive navigation, saved bookmarks, weekly synthesis, source/Top Venue breakdown, and urgent system/OAuth reminders (keep system/OAuth reminders on the Hub portal, not cluttering daily pages).
   - **Chat Response**: Keep chat focused on **execution status (X/36 queried, failures, connector issues) and dev/ops notes**—do not dump long article lists in chat once the dashboard is presented.
8. **Privacy & Sanitization (Before Git Commit / GitHub Pages Deployment)**:
   - Never expose personal email addresses (`@gmail.com`), `mail.google.com` links with `authuser=` or message/thread IDs (only the generic `https://mail.google.com/mail/u/0/` portal link from `SOURCES.yaml` is permitted for the `Gmail personal` coverage row), newsletter unsubscribe/referral tracking tokens, private non-AI emails (legal/banking/travel), or OAuth secrets in `runs/`, `index.html`, or `state/`. Replace newsletter links with public web-version URLs.
   - Always run `python3 scripts/validate.py` and `python3 scripts/privacy_audit.py` before committing or deploying.
9. **Mandatory Language**: Always respond and generate all dashboard UI/briefing text in **Traditional Chinese (繁體中文)** regardless of prompt language (keep proper nouns, org names, and original paper titles in English).
