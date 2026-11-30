# MONTHLY_REVIEW.md | 每月 28 號覆蓋率、隱私安全與架構稽核

每月 28 號早上約 08:15（America/Chicago）執行：
1. 讀取 `AGENTS.md`、`config/*`、`state/dedup_index.jsonl` 及過去一個月 `runs/` 下的所有 `briefing.md` 與 `coverage.csv`。
2. 統計過去一個月的實際來源查詢成功率、主題分布（區分 Track A 個人研究與 Track B 整體 AI 趨勢）、連接器失敗與降級頻率、時效違規與盲區，以及有可靠分母時的去重率。
3. **隱私與公開資料雙重稽核（Mandatory Double Check）**：
   - 執行 `python3 scripts/privacy_audit.py --markdown --out runs/monthly-YYYY-MM/privacy_audit.md`，確認 `index.html`、`runs/**/*` 與整個 Git 追蹤檔案不含個人信箱、`mail.google.com` 私人連結、電子報退訂／追蹤 token、非 AI 私人郵件關鍵字或 OAuth 機密。
   - 同步檢查 `state/system_alerts.json` 中的 Gmail OAuth Token 狀態與距離 7 天 Testing 到期提醒之紀錄。
4. 檢視是否需增刪官方來源、白名單會議或研究關鍵字；產出繁體中文月度稽核報告存於 `runs/monthly-YYYY-MM/`（未經使用者明確同意不得自動修改 `config/` 規則）。
5. 稽核完成後，執行 `python3 scripts/build_portal.py`、`python3 scripts/validate.py`，並執行 `python3 scripts/package_monthly.py` 將核心程式碼、規則檔與狀態打包至 `archive/daily-ai-info-hub-YYYY-MM.zip` 進行本地月度封存。
