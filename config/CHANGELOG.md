# CHANGELOG

- **v1.5 (2026-11-30)**：新增通用並行 Worker 機制（`scripts/run_worker.sh`、`scripts/run_workers_batch.py`）支援官網部落格、Preprints、Top Venues 與週／月報前處理批量平行執行；`scripts/resolve_model.py` 以 `gemini-4-hydrogen-high` 為主協調者、輕量 Gemini（`3.8-flash` / `4-hydrogen-low`）為 Worker 並動態偵測可用模型；所有 CLI Worker 預設自動清理暫時 Session 以免污染 CLI Project 清單。
- **v1.4 (2026-11-30)**：納入 2026/2027 Top Venue 跨期選輯與來源組成統計。

- **v1.3 (2026-11-30)**：新增跨日總覽首頁生成器 `scripts/build_portal.py`（`index.html` 含每日回顧內嵌預覽、跨日收藏庫匯出匯入、全域檢索與趨勢圖）；納入 `intel-worker`（`flash` 輕量模型）子代理分工規範；新增每週日精華摘要機制（`config/WEEKLY_REVIEW.md` + 週排程）；新增 `scripts/privacy_audit.py` 與 `scripts/check_health.py`（於 Hub 首頁顯示 OAuth 7 天到期提醒與月度隱私雙重稽核）。
- **v1.2 (2026-11-30)**：專案更名為 `daily-ai-info-hub`（含輸出檔名 `daily_ai_info_hub.html`）；暫不納入 `Gmail school`（有效來源調整為 36 項）；改以本地 Git 與 GitHub Pages 為主，移除 Google Drive 依賴；新增 `runs/` 強制脫敏驗證與每月 28 號稽核後本地 zip 打包腳本 `scripts/package_monthly.py`。
- **v1.1 Universal (2026-11-30)**：移除 ChatGPT Space Pages 與單一工具鏈綁定，改以 `AGENTS.md`（並透過 `CLAUDE.md` / `GEMINI.md` symlink 通用於各大代理）；新增雙軌 Research Radar（個人研究相關 vs. 整體 AI 趨勢）、解除強制 CUSP 標籤、加入國防純硬體採購過濾閘門、`active_deadline_window` 獨立分類、雙層儲存（HTML 互動儀表板 + 輕量 Markdown 索引）與 GitHub Pages 發布前脫敏規則。
- **v1.0 (2026-11-28)**：初始 AOS 規範、混合來源清單、26 個會議白名單與月度稽核架構。
