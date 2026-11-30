# Live Execution Coverage Audit (`daily-ai-info-hub` v1.2)
- **Status**: `PARTIAL_CONNECTOR_LIMITED` (35/36 active registry units queried; 1 unavailable connector `Gmail personal`).
- **Execution Timestamp (Actual Cutoff)**: `2026-11-30T14:54:50-06:00` (`20:54 UTC`).
- **Configuration Read**: `AGENTS.md`, `config/AOS.md`, `config/SOURCES.yaml` (`v1.2-local-github`), `config/RESEARCH_PROFILE.md`, `config/venues.json`, `state/dedup_index.jsonl` (14 existing records).
- **Venue Tracker Status**: Live query to `github.com/chungenyu6/venue-tracker` `conference_tracker.md` returned no public hits (private or renamed); fell back to `config/venues.json` (`2026-11-01` snapshot, 26 whitelisted venues).
- **Unavailable Connectors**:
  1. `Gmail personal`: `google-workspace` MCP returned OAuth client credential error (`OAuth client secrets file not found at /home/johnny/.google_workspace_mcp/client_secret.json`). Marked `failed` per `AGENTS.md` Section 2 and surfaced in top Degraded Banner.
- **Query Execution Breakdown (36 Registry Units)**:
  - `success_results`: 13 (Official 4, Academic Core 3, Auxiliary 6)
  - `success_empty`: 22 (Official 18, Academic Core 3, Auxiliary 1)
  - `failed`: 1 (`Gmail personal` — missing OAuth client secret)
  - `not_queried`: 0
  - **Query Execution Rate**: `35/36` (`97.2%`).
- **Deduplication & Freshness Verification**:
  - Previously recorded `2026-11-30` items in `state/dedup_index.jsonl` (`arXiv:2611.26023`, `arXiv:2611.27407`, `arXiv:2611.05417`) were deduplicated and excluded from this delta.
  - 6 new papers (`arXiv:2611.37888`, `arXiv:2611.35547`, `arXiv:2611.35642`, `arXiv:2611.36564`, `arXiv:2611.37375`, `arXiv:2611.35081`) verified directly via arXiv / Hugging Face Papers and appended to `state/dedup_index.jsonl`.
  - Official URLs and dates verified directly (`OpenAI` 2026-11-30, `Anthropic` 2026-11-30, `Microsoft Research` 2026-11-30, `AWS` 2026-11-29); `NIST AMS 100-88` (2026-11-10) and `NVIDIA Falkor` (2026-11-19) excluded as >7d; `DIU SWAP-USV Sprint 2` and `DARPA FLASH RFI` placed in `即將截止提醒` (`2026-11-30` deadlines).
