# Agent Operating System (AOS) · Configuration v1.2 (Local & GitHub Pages)

**Configuration v1.2 · 2026-11-30 · 本地 Git 與 GitHub Pages 適配版**。本規範為 `daily-ai-info-hub` 的持久化執行規則，採本地結構化儲存、互動式網頁輸出與每月 28 號稽核打包機制，並支援後續一鍵部署至 GitHub Pages。

## 1. 執行流程
1. **載入規範與白名單**：讀取本 `AOS.md`、`SOURCES.yaml`、`venues.json` 與歷史去重索引 `state/dedup_index.jsonl`，記錄實際執行時間（Cutoff）與設定版本。
2. **逐項查詢與連接器檢查**：依序執行 Gmail（個人信箱）、22 個官方網站、6 個學術核心與 7 個輔助來源（共 36 項）；若任何連接器不可用（如 Gmail OAuth 憑證未設定），必須標記為 `failed` 並在儀表板頂部顯示「降級警示」，不得標為 `success_empty`。
3. **來源策展與雙軌研究篩選**：
   - **Gmail 電子報**：本身已經過科技/產業策展，提取所有符合科技趨勢或研究主題之項目。
   - **官方網站主動搜尋**：嚴格過濾純硬體採購或無關公關稿，僅保留與 AI、UAV/ISR、自主系統、雲端基礎設施或代理安全相關之項目。
   - **Research Radar 雙軌架構**：
     - **Track A｜個人研究相關**：涵蓋 UAV/ISR/Remote Sensing/Edge AI、AI Reliability/UQ/Calibration、Multi-Agent Reasoning/Collective Uncertainty/Adaptive Routing、Falsification/Stress Testing/Agent Safety。僅在確實相關時才貼上 `CUSP` 標籤，統一以「研究關聯」欄位說明，不強行套用 CUSP。
     - **Track B｜整體 AI 研究與產業趨勢**：追蹤 alphaXiv / Hugging Face 高熱度論文與新興範式（如 Recursive Transformer、Recursive Self-Improvement、蒸餾與系統架構突破）。
4. **時效與白名單核實**：嚴格區分「7 天內新發布」與「過期但即將截止的 RFI（`active_deadline_window`）」，且區分 `Preprint`、`Workshop` 與 `Peer-reviewed`。
5. **雙層儲存與視覺化輸出規則（本地 Git / GitHub Pages）**：
   - **閱讀層（單頁互動儀表板）**：每日產出單頁互動式網頁 `runs/YYYY-MM-DD/daily_ai_info_hub.html`，保留完整 CSS/JS 互動功能。
   - **檢索與稽核層（輕量純文字紀錄）**：同步保留精簡文字簡報 `runs/YYYY-MM-DD/briefing.md`、`coverage.csv`、`audit.md` 與持續更新的 `state/dedup_index.jsonl`，專供跨日快速全文檢索與每月 28 號 Coverage Review Audit 使用。
   - **脫敏與月度打包**：寫入 `runs/` 前先執行隱私脫敏並跑過 `scripts/validate.py`；待每月 28 號稽核完成後，執行 `scripts/package_monthly.py` 將規則檔、程式碼與狀態索引打包為本地壓縮檔存於 `archive/`。
6. **語言規範**：無論提問語言為何，所有簡報、網站介面與對話回覆一律使用**繁體中文**（專有名詞、機構名稱與論文原題保留英文）。
