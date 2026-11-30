# Live Execution Coverage Audit (`codex_run`)
- **Status**: `PARTIAL_CONNECTOR_LIMITED` (36/37 registry units queried; 1 unavailable connector `Gmail school`).
- **Execution Timestamp (Actual Cutoff)**: `2026-11-28T12:01:52-06:00` (`18:01 UTC`).
- **Configuration Read**: `config/AOS.original.md` v1.0 (`2026-11-28`) read in full from local bundle.
- **Venue Tracker Status**: Live read of `https://github.com/chungenyu6/venue-tracker/blob/main/conference_tracker.md` **failed** (`google:browse` restricted to search-result URLs and `google:search` returned 0 results for the repo). Fell back to AOS v1.0 snapshot (`2026-11-01`, blob SHA `d845d8000025e2e03d1e02b66b0bdf529c4a9000`, 26 venues) as mandated by AOS.
- **Unavailable Connectors / Write Targets**:
  1. `Gmail school`: Not available in runtime (only `[personal-gmail]` OAuth profile is active). Recorded as `failed`, not `success_empty`.
  2. `ChatGPT Space Pages` (`page_88a4272cf3908191a9557a038e6f803f`, `page_575ca1c5b39881919bc1fc76bbe0c84a`): Auth-gated / no ChatGPT connector; furthermore `AGENTS.md` prohibits Page writes in comparison mode.
  3. `Scheduled Runtime`: Executed interactively, not via `automations/schedules.json` cloud cron.
- **Query Execution Breakdown (37 Registry Units)**:
  - `success_results`: 21 (Gmail personal 1, Official 8, Academic Core 5, Auxiliary 7)
  - `success_empty`: 15 (Official 14, Academic Core 1 [PMLR])
  - `failed`: 1 (`Gmail school` — unavailable connector)
  - `not_queried`: 0 (vs. 26 `not_queried` in ChatGPT baseline `run/coverage.csv`)
  - **Query Execution Rate**: `36/37` (97.3%) vs. baseline `11/37` (29.7%).
- **Freshness, Provenance & Deduplication**:
  - `arXiv:2611.34112` (Nov 25–26) included within 72h; `2611.31228` (Nov 23) and `2611.29284` (Nov 22) excluded (>72h).
  - `DARPA FLASH RFI` verified as posted Nov 3–4, 2026 (24d old, outside 7d window) and excluded from new items.
  - `HF 2611.33148` & `2611.32918` cross-referenced from `Marktechpost AI` email to canonical Hugging Face paper pages.
  - Original figures: not retrieved (no image download/embedding pipeline in this run; no fabricated charts).
