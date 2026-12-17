# COVERAGE_LOG.md | 每日可稽核紀錄規範

每次執行須產出 `coverage.csv`（並同步內嵌於儀表板）與 `audit.md`，記錄：
- 執行日期與精確 Cutoff 時間、設定版本、Venue Tracker 狀態（即時或快照日期）。
- `config/SOURCES.yaml` 全部預定來源（目前 40 項）的 `source`、`status`（僅限 `success_results`、`success_empty`、`failed`、`not_queried`）、`window`、`query` 與 `note`。
- **嚴禁將連接器缺失標為 `success_empty`**：任何未授權（如 Gmail OAuth 斷線）、逾時或無備援可查證之來源一律標為 `failed` 並顯示降級警示；若純前端 SPA／WAF 官網（如 `Anduril`、`Palantir`、`DoD/CDAO`、`Shield AI`）已透過官方 RSS、`sitemap.xml` 或 `search_web` 官方頁面完成實體內容檢索與驗證，可標記 `success_*` 並於 `note` 註明使用之公開替代路徑。
- 記錄本次寫入 `state/dedup_index.jsonl` 之新增條目數與跨平台去重排除數。
