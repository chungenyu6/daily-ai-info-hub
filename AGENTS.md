# AGENTS.md — daily-ai-info-hub v1.3 (Universal Entry Point)

> **Authoritative Entry Point**: This file (`AGENTS.md`) is the single source of truth for any AI agent (Antigravity, Claude Code, Gemini, Codex, or CLI runner). `CLAUDE.md` and `GEMINI.md` are symlinks pointing to this file.

## 1. Core Execution Workflow
1. **Load Config & State First**: Read `AGENTS.md`, `config/AOS.md`, `config/SOURCES.yaml`, `config/RESEARCH_PROFILE.md`, `config/venues.json`, and `state/dedup_index.jsonl` before any search. Record the actual execution timestamp (`Cutoff`) and configuration version (`v1.3`).
2. **Subagent Fan-Out (Context Hygiene & Tiered Models)**:
   - **Coordinator (Primary Reasoning Model)** keeps its context clean by delegating raw source querying, web/arXiv fetching, and structured field extraction (`problem`, `method`, `results`, `limits`) to lightweight worker subagents (e.g., `Model: "flash"` / `intel-worker` in Antigravity, `Sonnet` in Claude Code, or smaller worker models in Codex/Vertex).
   - Recommended parallel worker split:
     - **Worker 1 — Gmail Newsletters**: Query `Gmail personal`, filter out non-AI personal/legal/travel/job emails, extract all tech/finance items and public web URLs.
     - **Worker 2 — Defense & Gov Official (13 sites)**: Query `Anduril` through `NIST`, apply the kinetic-hardware Relevance Gate and `active_deadline_window_days`.
     - **Worker 3 — Tech & Cloud Official (9 sites)**: Query `OpenAI` through `Google Cloud` within 24h/7d windows.
     - **Worker 4 — Academic Core & Auxiliary (13 sources)**: Query `arXiv`, `alphaXiv`, `Hugging Face`, `OpenReview`, `PMLR`, proceedings, and auxiliary trackers; fetch abstracts and return compact structured JSON.
   - **Coordinator Synthesis**: The main model performs cross-source deduplication against `state/dedup_index.jsonl`, Track A/B relevance judgment, dashboard/briefing generation, and final verification.
3. **Check Connectors & Degraded Mode**:
   - Query every scheduled source in `config/SOURCES.yaml` (36 registry units: 1 Gmail, 22 Official, 6 Academic Core, 7 Auxiliary).
   - **Never treat an unavailable connector as `success_empty`**: if Gmail MCP or any connector lacks auth/access, mark it `failed` in `coverage.csv` and render a **Degraded Banner** at the top of the HTML dashboard.
   - For `venues.json`, attempt live check of `conference_tracker.md` if GitHub is accessible; otherwise fall back to `config/venues.json` (`2026-11-01` snapshot) and mark the fallback explicitly.
4. **Source Curation & Relevance Gate**:
   - **Gmail Newsletters (24h, exclude LinkedIn)**: Already pre-curated tech/industry digests (`Marktechpost AI`, `Latent Space AINews`, `TLDR`, `TLDR AI`, `TLDR Founders`, `Turing Post`, `財報狗`). Extract **all** relevant tech/research items—never sample just 1 item per email.
   - **Official Websites (24h primary, 7d backfill)**: Apply a strict **Relevance Gate** on defense primes (`Lockheed Martin`, `RTX`, `AeroVironment`, `Anduril`, `Palantir`, `Shield AI`, `Skydio`) and gov labs (`DARPA`, `DIU`, `ARL`, `AFRL`, `DoD/CDAO`, `NIST`): keep ONLY announcements involving **AI/autonomy, UAV/UAS/UGV, ISR, sensor fusion, C2 AI, edge AI, or simulation/assurance**. Filter out pure kinetic hardware/missile procurement PR.
   - **Active Deadlines**: Items posted >7 days ago whose submission deadline is within `7 days` (`active_deadline_window_days: 7`) belong in a separate **Upcoming Deadlines** category, never mixed into 7d new releases.
5. **Two-Track Research Radar & Flexible Tagging**:
   - **Track A — Core Research Alignment**: UAV/ISR/Remote Sensing/Edge AI/Robotics; AI Reliability/UQ/Calibration; Multi-Agent Reasoning/Collective Uncertainty/Adaptive Routing; Falsification/Stress Testing/Agent Safety.
   - **Track B — Overall AI Research & Industry Trends**: Popular/high-velocity papers from `alphaXiv`, `Hugging Face Papers`, or newsletters (e.g., Recursive Transformers, Recursive Self-Improvement, distillation, architecture shifts).
   - **Tagging Rule**: Use a unified **研究關聯 (Research Relevance)** field. Apply the `CUSP` tag **only** when a paper genuinely connects to CUSP; do NOT force CUSP onto every paper.
6. **Deduplication & Verification**:
   - Check every candidate paper/URL against `state/dedup_index.jsonl` (delta-only reporting across days unless a preprint is formally accepted at a whitelisted venue).
   - Dereference embedded `arXiv` / `Hugging Face` links from newsletters to canonical pages.
   - Distinguish `Preprint`, `Workshop`, `Peer-reviewed`, `Open Source`, and `Unverified Community Discussion`. Never fabricate data, charts, or URLs.
7. **Output Split (Dashboard, Hub Portal & Chat)**:
   - **Daily HTML Dashboard (`runs/YYYY-MM-DD/daily_ai_info_hub.html`)**: Self-contained single-file HTML/CSS/JS (Tailwind + Chart.js) containing the **今日核心增量 (Daily Digest)**, interactive category/search/bookmark filters, Two-Track Research Radar, and 36-row Coverage Audit + multi-day trend charts.
   - **Lightweight Text Archive (`runs/YYYY-MM-DD/briefing.md`, `coverage.csv`, `audit.md`)**: Kept for fast full-text search, `state/dedup_index.jsonl` updates, Weekly Synthesis (`config/WEEKLY_REVIEW.md`), and Monthly 28th Audit (`config/MONTHLY_REVIEW.md`).
   - **Portal Homepage & Health (`index.html`, `state/system_alerts.json`)**: Run `python3 scripts/check_health.py` and `python3 scripts/build_portal.py` so the Hub homepage shows cross-day archive navigation, saved bookmarks, weekly synthesis, and urgent system/OAuth reminders (keep system/OAuth reminders on the Hub portal, not cluttering daily pages).
   - **Chat Response**: Keep chat focused on **execution status (X/36 queried, failures, connector issues) and dev/ops notes**—do not dump long article lists in chat once the dashboard is presented.
8. **Privacy & Sanitization (Before Git Commit / GitHub Pages Deployment)**:
   - Never expose personal email addresses (`@gmail.com`), `mail.google.com` links with `authuser`, newsletter unsubscribe/referral tracking tokens, private non-AI emails (legal/banking/travel), or OAuth secrets in `runs/`, `index.html`, or `state/`. Replace Gmail links with public web-version URLs.
   - Always run `python3 scripts/validate.py` and `python3 scripts/privacy_audit.py` before committing or deploying.
9. **Mandatory Language**: Always respond and generate all dashboard UI/briefing text in **Traditional Chinese (繁體中文)** regardless of prompt language (keep proper nouns, org names, and original paper titles in English).
