# daily-ai-info-hub 2026 年 12 月月度覆蓋率、隱私安全與架構稽核報告

- **稽核日期**：`2026-12-28`（America/Chicago `08:15` 排程週期）
- **稽核範圍**：`2026-12-01` 至 `2026-12-28`（12 月完整 28 日），並納入 `2026-11-28` 至 `2026-11-30` 系統啟動基線（全期共 **31 日**簡報、`30` 份 `coverage.csv`、W49–W52 共 **4** 份週報）
- **設定版本演進**：`v1.0/v1.1`（36–37 源）→ `v1.7`（12/02–03 擴至 40 源）→ `v1.8`（12/18 精簡為 38 源）→ `v1.9`（12/25 起調整為 **45 源**）
- **設定檔變更狀態**：依 `config/MONTHLY_REVIEW.md` 規範，本次稽核**未修改任何 `config/` 檔案**，僅於第 7 節提出修訂建議供審核。

---

## 1. 執行摘要（Executive Summary）

本月系統自 `2026-11-28` 上線並經歷四階段規則演進（`v1.4` / `AOS v1.5` 並行 Worker、程式化 HTML 儀表板、`alphaXiv MCP` 整合、國防減量與 Frontier Labs / 商用機器人擴編），整體運行趨於穩定：

- **來源查詢表現**：
  - **12 月（`12/01–12/28`，28 份 `coverage.csv`）**：共執行 `1,118` 源次查詢，成功 `999` 次（`success_results` `573` + `success_empty` `426`），整體查詢成功率 **`89.36%`**，失敗 `119` 次（`10.64%`），`not_queried` 為 `0`。
  - **全期（`11/28–12/28`，30 份 `coverage.csv`，不含 `11/29` 缺檔）**：共 `1,191` 源次，成功 `1,071` 次（`610` 有結果 + `461` 空結果），整體成功率 **`89.92%`**。
  - **演進效益**：`12/08–12/17` 期間因 Gmail OAuth 斷線、SPA/WAF 封鎖及 `IEEE Xplore`/`ACM DL` 持續受阻，單日成功率曾降至 **`77.5%–85.0%`**；自 `12/18` 切換 `v1.8` 並修復 OAuth 與官方 RSS/Sitemap 回退後，執行率回升至 **`92.1%–95.6%`**。
- **情報與研究產出**：
  - **12 月（28 日）**：累計收錄 **`792` 則**非論文增量情報與 **`224` 篇** Research Radar 論文（固定每日 8 篇，**Track A `168` 篇 / `75.0%`**、**Track B `56` 篇 / `25.0%`**），完全符合 `RESEARCH_PROFILE.md` 目標比例。
  - **全期（31 日）**：累計 **`818` 則**非論文增量與 **`248` 篇**論文（Track A `188` / Track B `60`）。
- **隱私與安全稽核**：`privacy_audit.py` 雙重掃描公開輸出 **`162` 檔**與 Git 追蹤全倉 **`194` 檔**皆為 **`0` 筆異常（PASS）**；Gmail OAuth 目前已重新授權（`age_days: 0.0`，距離 Testing 模式 7 天期限尚餘 `7.0` 天）。

---

## 2. 來源查詢成功率與階段覆蓋統計

### 2.1 分週覆蓋率演進（含版本切換對照）

| 週期區間 | 涵蓋天數 / `coverage.csv` 數 | 每日編制來源數 | 總源次 | 成功（有結果 / 空結果） | 失敗次數 | 整體成功率 | 主要影響事件 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| **啟動期** (`11/28–11/30`) | 3 天 / 2 份 | 37 → 36 | 73 | 72（37 / 35） | 1 | **98.63%** | `11/28` `Gmail school` 未授權（`11/30` 移除）；**`11/29` 缺 `coverage.csv`** |
| **W49** (`12/01–12/06`) | 6 天 / 6 份 | 36 → 40 | 232 | 219（139 / 80） | 13 | **94.40%** | `12/02` 起 `IEEE Xplore`/`ACM DL` 開始失敗；`12/03` 新增台方 4 源；`12/04` 起 `Semantic Scholar` 429 |
| **W50** (`12/07–12/13`) | 7 天 / 7 份 | 40 | 280 | 234（141 / 93） | 46 | **83.57%** | `12/08–13` `Gmail personal` OAuth 失效、`Shield AI`/`DoD/CDAO` 403；`12/07` 起 `OpenReview` 403 |
| **W51** (`12/14–12/20`) | 7 天 / 7 份 | 40 → 38 | 274 | 232（148 / 84） | 42 | **84.67%** | `12/14–17` `Anduril` 斷訊且 Gmail 續斷（`12/17` 最低 `77.5%`）；`12/18` `v1.8` 移除 IEEE/ACM 並修復 OAuth 與 DoD RSS 後跳升至 `92.1%` |
| **W52 + 12/28** (`12/21–12/28`) | 8 天 / 8 份 | 38 → 45 | 332 | 314（145 / 169） | 18 | **94.58%** | `12/21` 起 `Shield AI` 回退穩定；`12/25` `v1.9` 擴至 45 源（`95.6%`）；`12/27–28` `CVF` 出現 403（`93.3%`） |
| **12 月合計** (`12/01–12/28`) | **28 天 / 28 份** | 36–45 | **1,118** | **999（573 / 426）** | **119** | **89.36%** | 月中 OAuth 與 WAF 問題已於月底大幅收斂 |

### 2.2 失敗來源與波動來源明細（12 月 28 份紀錄統計）

以下列出 12 月期間曾發生 `failed` 之所有來源（其餘未列名之核心官方部落格、雲端平台、`arXiv`/`alphaXiv`/`Hugging Face`/`PMLR`/`ACL Anthology`/`other formal proceedings`/`author GitHub`、台灣 4 來源及 `v1.9` 新增之 10 項來源，於有效查詢日均達 **`100.0%`** 成功率）：

| 來源名稱 | 12 月納入天數 | 有結果 (`success_results`) | 空結果 (`success_empty`) | 失敗 (`failed`) | 12 月成功率 | 失敗時段與主要原因 |
| --- | :---: | :---: | :---: | :---: | :---: | --- |
| **Semantic Scholar** | 28 | 4 | 0 | **24** | **14.3%** | `12/04–08`、`12/10–28`；Graph API 持續回傳 HTTP 429 限流／Bot Challenge |
| **OpenReview** | 28 | 6 | 0 | **22** | **21.4%** | `12/07–28` 連續失敗；首頁僅 SPA 殼層且 `api2.openreview.net` 回傳 HTTP 403 |
| **IEEE Xplore** *(已移除)* | 17 | 0 | 1 | **16** | **5.9%** | `12/02–17`；Akamai WAF / HTTP 418 / API 405 封鎖，已於 `v1.8` 移除 |
| **ACM DL** *(已移除)* | 17 | 0 | 1 | **16** | **5.9%** | `12/02–17`；Cloudflare 403 封鎖，已於 `v1.8` 移除 |
| **Shield AI** | 28 | 4 | 11 | **13** | **53.6%** | `12/08–20` Cloudflare 403 失敗；`12/21` 起改採 `search_web` 驗證恢復 100% |
| **DoD/CDAO** | 28 | 4 | 14 | **10** | **64.3%** | `12/08–17` `si.mil` Akamai 403；`12/18` 起切換至 `war.gov` RSS 恢復 100% |
| **Gmail personal** | 28 | 18 | 0 | **10** | **64.3%** | `12/08–17` 因 OAuth 憑證失效／Testing 7 天過期連續失敗；`12/18` 復原後 100% |
| **Anduril** | 28 | 2 | 22 | **4** | **85.7%** | `12/14–17` JS SPA 無法直接檢索；`12/18` 起採 `sitemap.xml` + `search_web` 恢復 |
| **CVF** | 28 | 26 | 0 | **2** | **92.9%** | `12/01–26` 連續成功，僅 `12/27–28` `openaccess.thecvf.com` 回傳 HTTP 403 |
| **Palantir** *(已移除)* | 24 | 5 | 18 | **1** | **95.8%** | 僅 `12/17` JS SPA 標為失敗；`v1.9` 因精簡純國防合約來源移出清單 |
| **OpenAlex** | 28 | 27 | 0 | **1** | **96.4%** | 僅 `12/11` 偶發 503／DNS 解析異常，其餘 27 日皆穩定作為輔助交叉檢索主力 |

---

## 3. 主題分布、雙軌研究雷達與週期趨勢彙整

### 3.1 Research Radar 雙軌與來源／頂會組成（`run_data.json` 精確統計）

| 指標維度 | 12 月統計（`12/01–12/28`，共 224 篇） | 全期統計（`11/28–12/28`，共 248 篇） | 規範檢核 |
| --- | --- | --- | --- |
| **Track A（Core Research）** | **168 篇（75.0%）** | **188 篇（75.8%）** | 符合 60–75% 目標區間 |
| **Track B（Industry / Trend）** | **56 篇（25.0%）** | **60 篇（24.2%）** | 符合 25–40% 目標區間 |
| **來源：`arXiv`** | 70 篇（31.3%） | 73 篇（29.4%） | 72h 視窗新鮮度穩定 |
| **來源：`Top Venue`** | **56 篇（25.0%）** | **58 篇（23.4%）** | 12 月達成每日固定 2 篇跨期收錄 |
| **來源：`alphaXiv`** | 51 篇（22.8%） | 51 篇（20.6%） | 12/02 接入 MCP 後精準度顯著提升 |
| **來源：`Hugging Face`** | 47 篇（21.0%） | 52 篇（21.0%） | 含熱門論文讚數與開源標記 |
| **來源：`unknown`（啟動初期）** | 0 篇（0.0%） | 14 篇（5.6%） | 僅存在 `11/28–29` 早期格式，12 月已完全標準化 |
| **`CUSP` 標籤數量** | **0 篇（0.0%）** | **4 篇（1.6%）** | 符合「僅於確實直接相關時才貼標籤」之嚴格規範 |

- **2026 / 2027 Top Venue 收錄分布（12 月含 `Top Venue` 56 篇 + 已錄取預印本 `venue_name` 5 篇 = 共 61 篇具頂會標註）**：
  - **2026 頂會（55 篇）**：`CVPR 2026`（10）、`NeurIPS 2026`（10）、`ICML 2026`（9）、`EMNLP 2026`（8）、`RSS 2026`（7）、`ACL 2026`（2，全期 3）、`UAI 2026`（2，全期 3）、`IJCAI 2026`（2）、`ICLR 2026`（2）、`EACL 2026`（1）、`WACV 2026`（1）、`AISTATS 2026`（1）。
  - **2027 早期公開頂會（6 篇）**：`ICLR 2027`（3）、`WACV 2027`（1）、`AAMAS 2027`（1）、`AAAI 2027`（1）。

### 3.2 非論文增量主題分類分布（`briefing_items`）

12 月共收錄 **`792` 則**非論文情報（全期 `818` 則）。分類結構反映 `12/24` `v1.9` 的重大架構重整：
- **`v1.4–v1.8` 舊分類（12/01–12/24，712 則）**：`AI Reliability / Eval`（`209`）、`企業與產品`（`185`，涵蓋至 12/28 累計）、`Cloud / 基礎設施`（`117`）、`即將截止提醒`（`93`）、`UAV / Defense AI`（`82`）、`產業財務`（`48`）。
- **`v1.9` 新分類（12/25–12/28，4 日實施成效）**：`Frontier Lab Research`（`6` 則，躍居第 1 順位）、`AI Reliability / Eval / Safety`（`16` 則）、`UAV / Robotics（商用／搜救／自主）`（`7` 則，獨立第 3 順位，納入 `Unitree` Dex5-S 開源與 `Agibot` 產線部署）、`產業財務 & 趨勢`（`26` 則，整合 `Hacker News` ≥ 200 分高訊號討論）、`國防與徵案動態`（**`3` 則**，成功將過往平均每日 ~3.4 則的國防與截止噪訊壓縮至每日 0–2 則上限）。

### 3.3 過去一個月各週核心技術與產業趨勢（並行週報摘要彙整）

1. **Week 1（W49 + `11/28–30`）— 系統基線、多代理 UQ 與加密搶跑**：
   - 研究焦點集中於**多代理不確定性與證偽**（NeurIPS `UMAS`/`FGSE`、EMNLP `Conformal Social Choice`、`PropUQ-MAS`）與 **GNSS 拒止 UAV 視覺定位**（NeurIPS `ContinuLoc`、RSS `D-Nav`、ICML `SPUR`），並出現「浮水印破壞 LLM 校準（`2612.06243`）」與「自我改進代理執行期檢查靜默失敗（`2611.29807`）」警訊。
   - 產業焦點為 OpenAI / Anthropic 針對 PQC 遷移提前至 `2027 H1`、AWS re:Invent 發表 `P7-VeraRubin` 與 `Ergo 1.1T`、Google Workspace MCP GA，以及美軍 `USAUTOWARCOM` 與 2027 DRAM 缺貨訊號。
2. **Week 2（W50，`12/07–13`）— 代理鷹架 Fail-Open 風險與機速攻防**：
   - 研究揭示 6 大 CLI 代理委派閘門 **100% Fail-Open** 風險（`When the Gate Fails`）、多代理可修復路由（`LoTIS`/`FactorRoute`）與長程 RSI 瓶頸（`Mini-Frontier-Lab` 僅 3.4%）。
   - 產業焦點為機速滲透攻防（Mozilla `GPT-6 Cyber`、Anthropic `Mythos` 72.4% 漏洞利用率）帶動 NIST `SI RMF 2.0` 與雲端 PQC 加速（含 Azure 台灣北部落地），以及台灣接裝首批 2 架 MQ-9B 與美方 FY27 NDAA 議程。
3. **Week 3（W51，`12/14–20`）— 序列保形校準、白箱監控去偽與台灣國防大額預算**：
   - 研究主線轉向**長軌跡序列 UQ**（EMNLP `TC-WRAPPER` 將失覆蓋由 83.5% 壓至 8.9%–9.7%）與揭露「推理動機繞過 CoT／白箱探針（`2612.29341`）」；GNSS 拒止與反無人機延伸至 `AntiUAV3D`（75.4 萬幀）與 `AutoFly`。
   - 台灣軍備局 321.94 億元非紅供應鏈採購案、海軍遠鴞與自殺無人艇徵詢引發大量追蹤，OpenAI / DeepMind / NVIDIA 密集推出低延遲決策與沙盒測試框架。
4. **Week 4（W52 + `12/28`，`12/21–28`）— Harness–Policy 解耦、代理校準與商用機器人開源**：
   - 研究顯示代理外殼（Harness）自動演化受限於底層執行器遵循度（EMNLP `Harness Updating` 僅差 ≤3.1 pp），並深化多目標 RSI 最佳化（NeurIPS `MoMHa`）、多輪代理校準（ICML `Agentic Calibration` 將 ECE 由 0.686 降至 0.031）與空中 12-DoF 操作基準（ICML `AIR-VLA`）。
   - 產業端於 `v1.9` 後清晰凸顯商用機器人實戰化（`Figure AI` The Loop、`Unitree` Dex5-S 開源、`Agibot` G2 自主並線），同時 Anthropic `Umber-Finch` 爭議（HN 1,876 分）與 NVIDIA 自持算力長租／EUV 佔比（HN 419 分）成為工程與算力趨勢焦點。

---

## 4. 連接器失敗、降級頻率與回復效能

1. **降級日數統計**：在 30 份 `coverage.csv` 中，僅 `11/30` 與 `12/01` 兩日為零失敗（`100%`），其餘 **28 日**皆至少有 1 項來源標為 `failed`（屬預期內的嚴格誠實回報機制，未將錯誤偽裝為 `success_empty`）。
2. **重大中斷事件 — `Gmail personal` 10 日斷訊（`12/08–12/17`）**：
   - Google Cloud OAuth App 處於 `Testing` 模式時，權杖於第 7 天自動失效，導致連續 10 日無法擷取 `TLDR AI`、`Latent Space`、`Turing Post`、`財報狗` 等電子報（形成台灣半導體／AI 財報與社群早報盲區）。
   - **目前狀態（`state/system_alerts.json`，`2026-12-28T14:07:49Z`）**：`oauth.status = "ok"`、`age_days = 0.0`、`testing_days_left = 7.0`（憑證已於今日更新），`check_health.py` 已正常提供第 5 天預警與第 6.5 天緊急提醒。
   - **Token 鎖定一致性**：`AOS.md` §1.5 已透過 `SSH_CONNECTION` 強制排程走檔案型 OAuth 憑證，避免與 `agy remote-control serve` 互搶 Keyring 導致斷線。
3. **WAF / JS SPA 降級與回退成功案例**：
   - **`IEEE Xplore` & `ACM DL`**：`12/02–17` 各失敗 16/17 日，因已被 `arXiv` / `OpenAlex` / 開放會議完全覆蓋，已於 `v1.8`（`12/18`）正式移除，大幅消除無效告警。
   - **`DoD/CDAO`、`Anduril`、`Shield AI`、`Meta`、`Microsoft`**：直連受 Cloudflare/Akamai 403 或純前端 SPA 阻擋後，依 `AOS.md` §2.1 改採 `war.gov` RSS、`sitemap.xml`、官方技術部落格 RSS（`research.meta.ai`、`devblogs.microsoft.com`）與 `search_web` 交叉驗證，自 `12/21` 起全數恢復 `100%` 可稽核狀態。
4. **尚未解決之持續失敗來源**：
   - **`Semantic Scholar`（24 日失敗）**：未申請專用 API Key 下，免費公共端點長期觸發 HTTP 429。
   - **`OpenReview`（22 日失敗）**：`api2.openreview.net` 持續回傳 HTTP 403，僅能依賴 `arXiv`、`OpenAlex`、`PMLR`、`ACL Anthology` 與官方議程頁面（`neurips.cc`/`iclr.cc`）間接補齊。
   - **`CVF`（2 日失敗）**：`12/27–28` 起 `openaccess.thecvf.com` 出現 HTTP 403，需持續觀察是否為暫時性 WAF 規則調整。

---

## 5. 時效違規、盲區與去重率稽核

### 5.1 紀錄完整性與時效盲區檢查
1. **檔案缺失異常（11 月啟動期）**：`runs/2026-11-29/` 僅產出 `briefing.md` 與 `run_data.json`，**缺失 `coverage.csv` 與 `audit.md`**；且 `weekly-2026-W49` 週報僅統計 `11/30–12/06`（未回溯 `11/28–29` 啟動期 7 篇論文）。
2. **長期靜默／停更來源**：
   - **`NCSIST`（中科院）**：12 月連續 **26 次**查詢皆為 `success_empty`（官網公告長期停滯於 `2026-10-29`）。
   - **`Tron Future`（創未來）**：12 月連續 **26 次**查詢皆為 `success_empty`（官網新聞停滯於 `2026-11-10` / `2026-11-16` MOU）。
   - **`arXiv` 週末批與限流**：週末（如 `12/05–06`、`12/19–20`、`12/26–27`）`arXiv` 無新公告屬正常發刊節奏；另 `12/17` 與 `12/27` 曾出現 `export.arxiv.org` HTTP 429，皆即時回退至 `arxiv.org/list/.../recent` 與 `alphaXiv MCP` 補齊。
   - **頂會部分盲區**：`12/23` 日報紀錄指出 `ojs.aaai.org` 具反爬蟲限制、`aamas2026` 官網偶發逾時，須依賴 `OpenAlex` / `arXiv` 錄取註記交叉發現。
3. **時效與分類校正紀錄（未發生系統性違規）**：
   - **嚴格新聞／論文零重疊**：自 `12/01` 啟用 `build_daily_dashboard.py` 與 `validate.py` 的 `validate_no_paper_in_briefing` 檢查後，全月 `run_data.json` **100% 通過**論文隔離驗證。
   - **執行期人工校正成功攔截**：`12/21` 修正並移除誤判截止日之 `DARPA-SN-27-16`（實為 `2027-12-29`）；`12/23` 剔除已過期徵案；`12/25` 修復 `HF Blog` 日期解析並過濾超時 PR 稿；`12/27` 排除 `Unitree` 重複新聞。
   - **Preprint 與 Top Venue 時效邊界**：Preprint 嚴守 `arXiv 72h` / `Hugging Face 72h` / `alphaXiv 7d`；2026–2027 白名單頂會依規範免受 7 天視窗限制並皆標明 `source_origin: Top Venue` 與具體 `venue_name`。

### 5.2 去重機制與去重率稽核
- **索引成長規模**：`state/dedup_index.jsonl` 至 `2026-12-28` 共計 **`246` 筆**唯一論文紀錄（`2026-11`：`22` 筆；`2026-12`：**`224` 筆**），**12 月每日 8 篇目標與 `dedup_index` 淨新增 `224` 筆完全 1:1 吻合（零跨日重複收錄）**。
- **狀態欄位一致性微瑕**：`dedup_index.jsonl` 中狀態分布為 `preprint` `137` 筆、`open-source` `64` 筆、`peer-reviewed` `45` 筆；對比 `run_data.json` 實際收錄 **`58` 篇** `Top Venue` 論文，主因部分具備開源程式碼的頂會論文被寫入為 `status: "open-source"` 而非 `"peer-reviewed"`（不影響 ID 去重功能，但建議未來統一優先標記 `"peer-reviewed"`）。
- **去重率分母限制說明（誠實稽核原則）**：依據 `config/MONTHLY_REVIEW.md`「僅於有可靠分母時計算去重率」之要求，由於每日執行係由 4 個並行 Worker 在各自平台（arXiv `recent?show=250` 單日數百篇、HF `limit=60`、alphaXiv `top 30`、PMLR/NeurIPS 數千篇議程目錄）先行過濾相關性並比對 `dedup_index` 後僅回傳 Top 候選給主協調者，**系統目前未在 `coverage.csv` 或 `audit.md` 統一寫入「通過 Track A/B 相關性門檻但因已存在 `dedup_index` 而遭排除之總候選篇數」之結構化分母**。僅可由已記錄之事件確認：`12/06` 單日排除與前 62 筆重疊候選、`12/20` 攔截 2 篇重複頂會候選，以及每日電子報／官方部落格皆透過跨日去重攔截前一日重發貼文。

---

## 6. 隱私與公開資料雙重稽核摘要（Mandatory Double Check）

已於今日執行 `python3 scripts/privacy_audit.py --markdown --out runs/monthly-2026-12/privacy_audit.md` 並驗證 `state/system_alerts.json`，結果如下：

- **稽核結論**：**`PASS`（全數通過，無阻斷發布項目）**
- **稽核時間 (UTC)**：`2026-12-28T14:18:02Z`（覆核含本報告後全數檔案）
- **公開網站檔案掃描（`index.html` + `runs/**/*`）**：共掃描 **`164` 檔**（涵蓋本報告及雙重稽核摘要），偵測異常 **`0` 筆**（無個人信箱字串、無 Gmail 私人郵件 ID 或帳號參數連結、無電子報退訂／追蹤權杖、無非 AI 私人郵件關鍵字、無 OAuth 機密或 API Key）。
- **Git 追蹤全檔案安全掃描**：共掃描 **`194` 檔**，偵測異常 **`0` 筆**。
- **設定檔本地隔離**：`config/SOURCES.yaml` 所含之個人帳號設定欄位僅供本地 MCP 查詢使用，且經 `.gitignore`／`_site/` 建置流程隔離，不會發布至公開 GitHub Pages。
- **OAuth 權杖健康狀態**：`state/system_alerts.json`（檢查時間 `2026-12-28T14:07:49Z`）顯示 `oauth.status = "ok"`、`age_days = 0.0`、`testing_days_left = 7.0`，目前僅有 `coverage-failed-2026-12-28`（`OpenReview`、`Semantic Scholar`、`CVF`）之來源降級警告。

---

## 7. 架構與 `config/` 規則調整建議（僅供審核，未自動修改）

基於本月 31 日實戰數據，建議使用者評估以下調整（需經您明確同意後再更新 `config/` 或 `scripts/`）：

1. **`OpenReview` 與 `Semantic Scholar` 檢索策略調整（`config/SOURCES.yaml` / `scripts/check_health.py`）**：
   - `Semantic Scholar` 本月失敗率高達 `85.7%`（24/28 天 HTTP 429），`OpenReview` 失敗率達 `78.6%`（22/28 天 HTTP 403）。
   - **建議**：若未打算申請 `Semantic Scholar` 專用 API Key，建議評估將其移出每日必填告警或降級為「按需補助端點」；`OpenReview` 可評估改查公開 RSS／`openreview-py` 認證或針對特定頂會年份之公開鏡像／`OpenAlex` 替代，避免長期在首頁觸發重複降級警示。
2. **`CVF` 持續觀察（`12/27–28` 新出現 403）**：
   - `CVF` 前 26 天維持 `100%` 成功率，建議先觀察 1 週是否解除 403 WAF 封鎖，暫不移除。
3. **台灣靜默來源評估（`NCSIST` 與 `Tron Future`）**：
   - 兩者本月皆為 `26/26` 次 `success_empty`。建議維持保留（因屬台灣在地國防關鍵節點，確認「今日無公告」本身即具情資價值），或可調整為僅在週報／每週兩次巡檢以降低每日執行時間。
4. **Gmail OAuth Testing 模式 7 天週期根本解法**：
   - 本月因 7 天過期造成 `12/08–17` 連續 10 天電子報盲區。建議於 Google Cloud Console 評估將自用 OAuth App 發布為正式狀態（或維持現有 `check_health.py` 5 天預警並固定每週日刷新授權）。
5. **可稽核性強化（建議小幅擴充 `scripts/` 與 `COVERAGE_LOG.md`）**：
   - 在 `scripts/validate.py` 新增「前一日必須同時存在 `coverage.csv` 與 `audit.md`」檢核，防止重演 `11/29` 缺檔問題。
   - 在 `audit.md` 或 `run_data.json` 新增結構化欄位 `dedup_excluded_papers` 與 `dedup_excluded_briefings`，使下個月（2027 年 1 月）月報能計算精確的**結構化去重率**。
   - 規範 `state/dedup_index.jsonl` 寫入邏輯：凡屬白名單 Top Venue 論文，即使同時開源程式碼，其 `status` 欄位一律優先標註為 `"peer-reviewed"`。
