# CHANGELOG

- **v1.2 (2026-11-30)**：專案更名為 `daily-ai-info-hub`（含輸出檔名 `daily_ai_info_hub.html`）；暫不納入 `Gmail school`（有效來源調整為 36 項）；改以本地 Git 與 GitHub Pages 為主，移除 Google Drive 依賴；新增 `runs/` 強制脫敏驗證與每月 28 號稽核後本地 zip 打包腳本 `scripts/package_monthly.py`。
- **v1.1 Universal (2026-11-30)**：移除 ChatGPT Space Pages 與單一工具鏈綁定，改以 `AGENTS.md`（並透過 `CLAUDE.md` / `GEMINI.md` symlink 通用於各大代理）；新增雙軌 Research Radar（個人研究相關 vs. 整體 AI 趨勢）、解除強制 CUSP 標籤、加入國防純硬體採購過濾閘門、`active_deadline_window` 獨立分類、雙層儲存（HTML 互動儀表板 + 輕量 Markdown 索引）與 GitHub Pages 發布前脫敏規則。
- **v1.0 (2026-11-28)**：初始 AOS 規範、混合來源清單、26 個會議白名單與月度稽核架構。
