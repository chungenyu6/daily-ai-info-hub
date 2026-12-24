# BRIEFING_TEMPLATE.md | 程式化儀表板與簡報規範

## 1. 互動式 HTML 儀表板 (`scripts/build_daily_dashboard.py` → `daily_ai_info_hub.html`)
每日禁止手寫完整 HTML；代理應輸出 `runs/YYYY-MM-DD/run_data.json` 與 `coverage.csv`，再呼叫 `python3 scripts/build_daily_dashboard.py --date YYYY-MM-DD` 套版生成：
- **頂部 KPI 與降級警示**：顯示設定版本、Cutoff 時間、返回總覽主頁連結、來源查詢率（X/45）、今日非論文增量、論文雷達數、已收藏數（雙分頁同步），以及任何失敗／回退連接器的醒目降級警示。
- **置頂「今日核心增量（Daily Digest）」**：集中呈現當日重點結論、研究亮點與即將截止提醒，讓使用者只看網站即可掌握全貌。
- **分頁結構與零重疊規範**：
  1. `今日增量總覽`：僅收錄非論文情報，固定依下列順序呈現（由 `build_daily_dashboard.py` 自動排序）：
     `Frontier Lab Research` → `AI Reliability / Eval / Safety` → `UAV / Robotics（商用／搜救／自主）`（第 3 位） → `企業與產品` → `Cloud / 基礎設施` → `產業財務 & 趨勢`（含 HN ≥ 200 分 1–3 則趨勢訊號） → `國防與徵案動態`（置於最末，每日上限 1–2 則 UAV/自主重點）；**嚴禁在此重複列出 Preprints 或頂會論文**。
  2. `Research Radar 雙軌`：集中收錄 Preprints 與 2026/2027 Top Venue 論文（Track A 新增 **RSI** 與 **Multi-Agent Systems / Agent Swarms**），含雙軌切換器、領域標籤篩選、僅看已收藏開關、來源與頂會組成統計，且**每張論文卡片皆提供 `☆ 收藏 / ★ 已收藏` 按鈕**（與首頁 Saved Hub 同步）及可展開細節。
  3. `來源覆蓋與跨日趨勢`：Chart.js 查詢狀態圓餅圖、多日真實增量趨勢長條圖與完整 45 項來源稽核明細表；**所有來源名稱（含 generic `Gmail personal` 入口）皆由 `config/SOURCES.yaml` (`source_urls`) 自動產生可點擊超連結**。

## 2. 脫敏與公開發布檢查
發布至 GitHub（含 GitHub Pages）前：`runs/` 目錄不得包含個人信箱（`@gmail.com`）、含 `authuser=` 或郵件 ID 之 `mail.google.com` 私人連結與非 AI 私人郵件紀錄；電子報項目應改附公開網頁版 URL。
