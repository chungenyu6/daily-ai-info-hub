# AGENTS.md — daily-ai-info-hub v1.2 (Universal Entry Point)

> **Authoritative Entry Point**: This file (`AGENTS.md`) is the single source of truth for any AI agent (Antigravity, Claude Code, Gemini, Codex, or CLI runner). `CLAUDE.md` and `GEMINI.md` are symlinks pointing to this file.

## 1. Core Execution Workflow
1. **Load Config & State First**: Read `AGENTS.md`, `config/AOS.md`, `config/SOURCES.yaml`, `config/RESEARCH_PROFILE.md`, `config/venues.json`, and `state/dedup_index.jsonl` before any search. Record the actual execution timestamp (`Cutoff`) and configuration version (`v1.2-local-github`).
2. **Check Connectors & Degraded Mode**:
   - Query every scheduled source in `config/SOURCES.yaml` (36 registry units: 1 Gmail, 22 Official, 6 Academic Core, 7 Auxiliary).
   - **Never treat an unavailable connector as `success_empty`**: if Gmail MCP or any connector lacks auth/access, mark it `failed` in `coverage.csv` and render a **Degraded Banner** at the top of the HTML dashboard.
   - For `venues.json`, attempt live check of `conference_tracker.md` if GitHub is accessible; otherwise fall back to `config/venues.json` (`2026-11-01` snapshot) and mark the fallback explicitly.
3. **Source Curation & Relevance Gate**:
   - **Gmail Newsletters (24h, exclude LinkedIn)**: Already pre-curated tech/industry digests (`Marktechpost AI`, `Latent Space AINews`, `TLDR`, `TLDR AI`, `TLDR Founders`, `Turing Post`, `財報狗`). Extract **all** relevant tech/research items—never sample just 1 item per email.
   - **Official Websites (24h primary, 7d backfill)**: Apply a strict **Relevance Gate** on defense primes (`Lockheed Martin`, `RTX`, `AeroVironment`, `Anduril`, `Palantir`, `Shield AI`, `Skydio`) and gov labs (`DARPA`, `DIU`, `ARL`, `AFRL`, `DoD/CDAO`, `NIST`): keep ONLY announcements involving **AI/autonomy, UAV/UAS/UGV, ISR, sensor fusion, C2 AI, edge AI, or simulation/assurance**. Filter out pure kinetic hardware/missile procurement PR.
   - **Active Deadlines**: Items posted >7 days ago whose submission deadline is within `7 days` (`active_deadline_window_days: 7`) belong in a separate **Upcoming Deadlines** category, never mixed into 7d new releases.
4. **Two-Track Research Radar & Flexible Tagging**:
   - **Track A — Core Research Alignment**: UAV/ISR/Remote Sensing/Edge AI/Robotics; AI Reliability/UQ/Calibration; Multi-Agent Reasoning/Collective Uncertainty/Adaptive Routing; Falsification/Stress Testing/Agent Safety.
   - **Track B — Overall AI Research & Industry Trends**: Popular/high-velocity papers from `alphaXiv`, `Hugging Face Papers`, or newsletters (e.g., Recursive Transformers, Recursive Self-Improvement, distillation, architecture shifts).
   - **Tagging Rule**: Use a unified **研究關聯 (Research Relevance)** field. Apply the `CUSP` tag **only** when a paper genuinely connects to CUSP; do NOT force CUSP onto every paper.
5. **Deduplication & Verification**:
   - Check every candidate paper/URL against `state/dedup_index.jsonl` (delta-only reporting across days unless a preprint is formally accepted at a whitelisted venue).
   - Dereference embedded `arXiv` / `Hugging Face` links from newsletters to canonical pages.
   - Distinguish `Preprint`, `Workshop`, `Peer-reviewed`, `Open Source`, and `Unverified Community Discussion`. Never fabricate data, charts, or URLs.
6. **Output Split (Dashboard vs. Chat)**:
   - **HTML Dashboard (`runs/YYYY-MM-DD/daily_ai_info_hub.html`)**: Self-contained single-file HTML/CSS/JS (Tailwind + Chart.js) containing the **今日核心增量 (Daily Digest)** at the top, interactive category/search/bookmark filters, Two-Track Research Radar, and 36-row Coverage Audit + multi-day trend charts.
   - **Lightweight Text Archive (`runs/YYYY-MM-DD/briefing.md`, `coverage.csv`, `audit.md`)**: Kept for fast full-text search, `state/dedup_index.jsonl` updates, and the Monthly 28th Coverage Review Audit.
   - **Portal Homepage (`index.html`)**: After generating a daily or monthly run, execute `python3 scripts/build_portal.py` to rebuild the cross-day archive, bookmark hub, global search, and trend portal.
   - **Chat Response**: Keep chat focused on **execution status (X/36 queried, failures, connector issues) and dev/ops notes**—do not dump long article lists in chat once the dashboard is presented.
7. **Privacy & Sanitization (Before Git Commit / GitHub Pages Deployment)**:
   - Never expose personal email addresses (`@gmail.com`), `mail.google.com` links with `authuser`, private non-AI emails (legal/banking/travel), or internal/unreleased project codenames in `runs/` HTML, Markdown, CSV, or JSON outputs. Replace Gmail links with public web-version URLs when publishing publicly.
   - Always run `python3 scripts/validate.py` before committing or deploying.
8. **Mandatory Language**: Always respond and generate all dashboard UI/briefing text in **Traditional Chinese (繁體中文)** regardless of prompt language (keep proper nouns, org names, and original paper titles in English).
