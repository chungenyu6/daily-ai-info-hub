# Agent Operating System (AOS) · Configuration v1.3 (Local & GitHub Pages)

**Configuration v1.3 · 2026-11-30 · 本地 Git、子代理分工與 GitHub Pages 適配版**。本規範為 `daily-ai-info-hub` 的持久化執行規則，採主代理協調＋輕量級子代理分工、本地結構化儲存、互動式總覽網站與週／月度自動稽核機制。

## 1. 執行流程與子代理分工
1. **載入規範與白名單**：主代理（強推理模型）讀取本 `AOS.md`、`SOURCES.yaml`、`RESEARCH_PROFILE.md`、`venues.json` 與歷史去重索引 `state/dedup_index.jsonl`，記錄實際執行時間（Cutoff）與設定版本。
2. **輕量級子代理分工（Context Hygiene）**：
   - 在 Antigravity 環境中，主代理（如 Gemini 4 Hydrogen High / Pro）應定義並派發 `Model: "flash"` 子代理並行負責原始資料查詢與結構化摘要萃取（Gmail 電子報、國防／政府 13 站、科技／雲端 9 站、學術核心與輔助 13 站），回傳精簡 JSON/Markdown 結果，保持主對話 Context 乾淨。
   - 若任何連接器不可用（如 Gmail OAuth 憑證過期或缺失），必須標記為 `failed` 並在單日儀表板顯示降級警示，不得標為 `success_empty`。
3. **來源策展與雙軌研究篩選**：
   - **Gmail 電子報**：提取所有符合科技趨勢或研究主題之項目，並將郵件連結轉換為公開網頁 URL。
   - **官方網站主動搜尋**：嚴格過濾純硬體採購或無關公關稿，僅保留與 AI、UAV/ISR、自主系統、雲端基礎設施或代理安全相關之項目。
   - **Research Radar 雙軌架構**：
     - **Track A｜個人研究相關**：涵蓋 UAV/ISR/Remote Sensing/Edge AI、AI Reliability/UQ/Calibration、Multi-Agent Reasoning/Collective Uncertainty/Adaptive Routing、Falsification/Stress Testing/Agent Safety。僅在確實相關時才貼上 `CUSP` 標籤。
     - **Track B｜整體 AI 研究與產業趨勢**：追蹤 alphaXiv / Hugging Face 高熱度論文與新興範式。
4. **時效與白名單核實**：嚴格區分「7 天內新發布」與「過期但即將截止的 RFI（`active_deadline_window`）」，且區分 `Preprint`、`Workshop` 與 `Peer-reviewed`。
5. **多層輸出、總覽入口與系統健康提醒**：
   - **單日層**：產出 `runs/YYYY-MM-DD/{daily_ai_info_hub.html,briefing.md,coverage.csv,audit.md}` 並更新 `state/dedup_index.jsonl`。
   - **總覽與警示層**：執行 `scripts/check_health.py`（檢查 OAuth 7 天 Testing 到期提醒與隱私狀態，寫入 `state/system_alerts.json`）與 `scripts/build_portal.py`（重建根目錄 `index.html`，將緊急或 OAuth 到期提醒顯示於總覽首頁而非單日頁）。
   - **週報與月報層**：每週日 `08:20 CST` 依 `WEEKLY_REVIEW.md` 產出每週精華；每月 28 號 `08:15 CST` 依 `MONTHLY_REVIEW.md` 執行覆蓋率＋隱私雙重稽核，並以 `scripts/package_monthly.py` 封存。
   - **強制檢查**：寫入與推送前必須通過 `scripts/validate.py` 與 `scripts/privacy_audit.py`。
6. **語言規範**：無論提問語言為何，所有簡報、網站介面與對話回覆一律使用**繁體中文**（專有名詞、機構名稱與論文原題保留英文）。
