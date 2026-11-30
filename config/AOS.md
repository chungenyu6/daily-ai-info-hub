# Agent Operating System (AOS) · Configuration v1.4 (Antigravity Runtime Rules)

**Configuration v1.4 · 2026-11-30 · Antigravity 執行與模型分工規範**。本檔專門規範 Antigravity 環境的排程與 CLI 子代理調度（Claude Code 與 Codex 可直接使用各自原生的 worker 機制，不需依賴本檔之 CLI 腳本）。

## 1. Antigravity 模型與 Worker 分工架構
1. **排程主執行模型（Path A 自動化腳本）**：
   - `scripts/run_daily.sh`、`scripts/run_weekly_digest.sh` 與 `scripts/run_monthly_audit.sh` 預設透過 `AGY_MODEL="claude-opus-4-6-thinking"` 呼叫 `agy -p` 執行深度分析與總覽合成。
   - 如需切換主模型，只需覆寫環境變數 `AGY_MODEL`（可用值：`claude-opus-4-6-thinking`、`claude-sonnet-4-6`、`gemini-4-hydrogen-high`、`gpt-oss-120b-medium`）。
2. **Antigravity 雙軌 Worker 調用**：
   - **輕量資料初篩**：在互動式對話中可使用 `invoke_subagent(..., Model="flash")` 快速抓取 Gmail 電子報列表與大量網頁清單，保持主對話 Context 乾淨。
   - **深度論文解析（Opus 4.6 Worker 腳本）**：針對指定論文網址或 PDF，透過 `scripts/run_opus_worker.sh "<url>"` 呼叫 `agy -p --model claude-opus-4-6-thinking` 產出嚴謹的結構化繁體中文 JSON（含 `source_origin`、`venue_name`、`problem`、`method`、`results`、`limits`、`alignment`）。

## 2. 來源、Top Venue 與視覺化規則
1. **36 項來源**：依 `SOURCES.yaml` 逐一查詢，不可用者一律標為 `failed`。
2. **Top Venue 跨期收錄**：arXiv / Hugging Face / alphaXiv 嚴守 72h–7d 視窗；`venues.json` 白名單之 **2026／已公開 2027 年 Top Venue 論文**不受 7 天視窗限制，每日目標挑選 **1–2 篇** 與 Track A 高度相關且未重複者（寧缺勿濫）。
3. **組成統計與健康提醒**：
   - 單日儀表板、週報與總覽首頁 `index.html` 須顯示論文之 **來源組成（arXiv / HF / alphaXiv / Top Venue）** 與 **具體 Top Venue 分類統計**。
   - `scripts/check_health.py` 每日檢查 OAuth Token（Testing 模式 7 天到期提醒）與隱私狀態，僅顯示於 `index.html` 總覽首頁頂部。
4. **語言與驗證**：全繁體中文輸出；每次寫入與推送前須通過 `scripts/validate.py` 與 `scripts/privacy_audit.py`。
