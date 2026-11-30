# MONTHLY_REVIEW.md | 每月 28 號覆蓋率與架構稽核

每月 28 號早上約 08:00（America/Chicago）執行：
1. 讀取 `AGENTS.md`、`config/*`、`state/dedup_index.jsonl` 及過去一個月 `runs/` 下的所有 `briefing.md` 與 `coverage.csv`。
2. 統計過去一個月的實際來源查詢成功率、主題分布（區分 Track A 個人研究與 Track B 整體 AI 趨勢）、連接器失敗與降級頻率、時效違規與盲區，以及有可靠分母時的去重率。
3. 檢視是否需增刪官方來源、白名單會議或研究關鍵字。
4. 產出繁體中文月度稽核報告（含真實數據圖表與待討論問題），存於 `runs/monthly-YYYY-MM/`；未經使用者明確同意不得自動修改 `config/` 規則。
5. 稽核完成後，執行 `python3 scripts/package_monthly.py` 將核心程式碼、規則檔與狀態打包至 `archive/daily-ai-info-hub-YYYY-MM.zip` 進行本地月度封存。
