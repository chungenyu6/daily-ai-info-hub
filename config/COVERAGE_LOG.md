# COVERAGE_LOG.md | 每日可稽核紀錄規範

每次執行須產出 `coverage.csv`（並同步內嵌於儀表板）與 `audit.md`，記錄：
- 執行日期與精確 Cutoff 時間、設定版本、Venue Tracker 狀態（即時或快照日期）。
- `config/SOURCES.yaml` 全部預定來源（目前 40 項）的 `source`、`status`（僅限 `success_results`、`success_empty`、`failed`、`not_queried`）、`window`、`query` 與 `note`。
- **嚴禁將連接器缺失標為 `success_empty`**：任何未授權、逾時或被阻擋之來源一律標為 `failed` 並於儀表板頂部顯示降級警示。
- 記錄本次寫入 `state/dedup_index.jsonl` 之新增條目數與跨平台去重排除數。
