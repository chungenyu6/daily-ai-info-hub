# Agent Operating System (AOS) · Configuration v1.5 (Antigravity Runtime Rules)

**Configuration v1.5 · 2026-11-30 · Antigravity 全域並行 Worker 與自動清理規範**。本檔專門規範 Antigravity 環境的排程與 CLI 子代理調度（Claude Code 與 Codex 可直接使用各自原生的 worker 機制，不需依賴本檔之 CLI 腳本）。

## 1. Antigravity 並行 Worker 與動態模型架構
1. **Workers 適用範圍（所有機械化／規則明確之任務）**：
   - 凡屬「讀網頁、抓論文摘要、過濾官網公關稿、讀電子報、每日／每週／每月文字前處理摘要」之重複性與格式固定工作，皆應批量派發多個並行 Worker，保持主協調者 Context 乾淨：
     - **Gmail 電子報 Worker**：過濾私人郵件並抽取科技／財經條目與公開 URL。
     - **官網／機器人／實驗室 Worker**：對 33 個非學術網站（含 Frontier Labs、`Hugging Face Blog`、`Berkeley BAIR`、`Ai2`、`IEEE Spectrum Robotics` RSS、`DJI Enterprise` RSS、中美機器人大廠、`Hacker News` ≥ 200 分限 1–3 則、以及精簡後之美台國防來源——國防每日上限 1–2 則 UAV/自主重點）執行時間窗與 Relevance Gate 篩選並結構化抽取。
     - **Preprint 與 Top Venue Worker**：批量抽取 `arXiv`、`Hugging Face`、`alphaXiv` 與 2026/2027 Top Venue 論文欄位；若啟用 `alphaxiv` MCP（`https://api.alphaxiv.org/mcp/v1`），優先調用其結構化工具（`get_hot_feed`、`get_for_you_feed`、`discover_papers`、`get_paper_content`、`answer_pdf_queries`、`read_files_from_github_repository`）直接檢索與讀取論文全文。
     - **週報／月報前處理 Worker**：先並行壓縮過去 7 天或 4 週的 `briefing.md` 與 `coverage.csv`，再交由主協調者歸納總結。
2. **多路並行與動態模型選取（`scripts/resolve_model.py`）**：
   - 可同時開 4–8 個並行 Worker（互動對話可用多個平行 `invoke_subagent`，需要 MCP 時須確保 `EnableMCPTools=true`；排程或 CLI 可用 `scripts/run_workers_batch.py` 搭配 `scripts/run_worker.sh`）。
   - `resolve_model.py` 會即時查詢 `agy models`：Coordinator 角色固定優先選用 `gemini-4-hydrogen-high`（其次 `xhigh` / `medium`）；Worker 角色固定優先選用輕量模型（`gemini-3.8-flash-*` 優先，過渡期自動選用 `gemini-4-hydrogen-low`），確保 Antigravity 模型清單變動時排程穩定執行。
3. **不殘留 CLI Session 垃圾（自動清理機制）**：
   - `scripts/run_worker.sh` 預設以 `--output-format json` 執行並在取回結果後自動執行 `agy conversations clean -y <conversation_id>`，避免大量一次性的抓取任務殘留在 CLI Project 對話清單中或膨脹歷史摘要庫。
   - **排程 Orchestrator 自動清理**：每日／每週／每月排程（`run_daily.sh`、`run_weekly_digest.sh`、`run_monthly_audit.sh`）一律透過 `scripts/run_scheduled_agy.py` 呼叫 `agy -p --output-format json`，結束後讀取該 Orchestrator 及其 `invoke_subagent` 子對話 ID 並執行 `agy conversations clean -y`，只保留乾淨文本 log 於 `logs/`，不污染交互式對話列表。
4. **程式化日報版型生成（`scripts/build_daily_dashboard.py`）**：
   - 代理每次只需產出結構化 `runs/YYYY-MM-DD/run_data.json` 與 `coverage.csv`，由 `python3 scripts/build_daily_dashboard.py --date YYYY-MM-DD` 自動套用固定公版 HTML、依 `CATEGORY_ORDER_MAP` 強制排列分類（`Frontier Lab Research` → `AI Reliability / Eval / Safety` → `UAV / Robotics（商用／搜救／自主）` → `企業與產品` → `Cloud / 基礎設施` → `產業財務 & 趨勢` → `國防與徵案動態` 最後）、驗證 `briefing_items` 不含學術論文重疊、注入 `Research Radar` 收藏按鈕，並從 `config/SOURCES.yaml` (`source_urls`) 帶入全 45 項來源固定超連結。
5. **OAuth Token 儲存一致性規範（防止 Remote Control 斷線）**：
   - `agy remote-control serve` 與 SSH 互動階段皆使用檔案型 OAuth 憑證（`~/.gemini/antigravity-cli/antigravity-oauth-token`），而本機 / `systemd` 直接呼叫 `agy -p` 預設會改用 GNOME Keyring，兩套儲存同時刷新會導致彼此 refresh token 衝突而使 Remote Control 斷線。
   - **強制規定**：所有排程與背景腳本（`run_daily.sh`、`run_weekly_digest.sh`、`run_monthly_audit.sh`、`run_worker.sh`）呼叫 `agy` 前**必須**設定 `export SSH_CONNECTION="${SSH_CONNECTION:-127.0.0.1 0 127.0.0.1 22}"`，強制 `agy` 統一走檔案型 token 儲存，禁止無保護地混用 Keyring。

## 2. 來源、Top Venue 與視覺化規則
1. **45 項來源**：依 `SOURCES.yaml` 逐一查詢，不可用者一律標為 `failed`。若官網屬純前端 SPA 或受 WAF 擋爬（例如 `Anduril`、`Shield AI`、`DoD/CDAO`），改採合法公開官方替代端點（`sitemap.xml`、`war.gov/DesktopModules/ArticleCS/RSS.ashx` 或 `search_web` 驗證官方新聞）並取得明確結果時，可依實際查核結果標為 `success_results` / `success_empty` 並於 `note` 寫明替代路徑。
2. **Top Venue 跨期收錄**：arXiv / Hugging Face / alphaXiv 嚴守 72h–7d 視窗；`venues.json` 白名單之 **2026／已公開 2027 年 Top Venue 論文**不受 7 天視窗限制，每日目標挑選 **1–2 篇** 與 Track A 高度相關且未重複者（寧缺勿濫）。
3. **組成統計與健康提醒**：
   - 單日儀表板、週報與總覽首頁 `index.html` 須顯示論文之 **來源組成（arXiv / HF / alphaXiv / Top Venue）** 與 **具體 Top Venue 分類統計**。
   - `scripts/check_health.py` 每日檢查 OAuth Token（Testing 模式 7 天到期提醒）與隱私狀態，僅顯示於 `index.html` 總覽首頁頂部。
4. **語言與驗證**：全繁體中文輸出；每次寫入與推送前須通過 `scripts/validate.py` 與 `scripts/privacy_audit.py`。
