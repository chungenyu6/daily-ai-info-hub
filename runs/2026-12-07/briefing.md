# 2026-12-07 daily-ai-info-hub 每日增量簡報（Delta · 36/40 成功 / 4 學術庫受阻）

- **執行時間 (Cutoff)**：`2026-12-07T08:00:08-06:00`（America/Chicago / `14:00 UTC`）
- **設定版本**：`AGENTS.md` v1.4 / `config/AOS.md` v1.5
- **來源執行率**：`36 / 40`（`90.0%`；`21 success_results` / `15 success_empty` / `4 failed` / `0 not_queried`；涵蓋 4 項台灣國防／無人機來源）
- **降級狀態**：學術來源 `OpenReview`（`api2.openreview.net` HTTP 403 `ChallengeRequiredError` / SPA 殼層無摘要）、`Semantic Scholar`（API HTTP 429 / 網頁 202 AWS WAF）、`IEEE Xplore`（APM 反爬蟲 / `/rest/search` HTTP 418）與 `ACM DL`（HTTP 403 Cloudflare 封鎖）無法取得可驗證論文全文，已如實標記為 `failed`。
- **Venue Tracker 狀態**：線上檢查 `conference_tracker.md` 成功（HTTP 200，`Last updated: 2026-11-01`），與本地 `config/venues.json`（26 個白名單頂會）一致。

## Executive Summary（整合 Gmail 電子報、美台防務、前沿安全與雙軌研究雷達）
1. **防務無人載具與機構轉型（Defense / Autonomy）**：
   - [國防部副部長徐斯儉參訪 2026 MOA EXPO](https://www.mnd.gov.tw/news/mnd/88404)（12/06）：體驗中科院 T112 步槍與人攜式刺針飛彈射擊訓練模擬器，並強調無人機產業朝機體輕量化、飛控智慧化及影像傳輸與酬載模組化發展。
   - [美國空軍部 CDAO 更名為 CDSO](https://www.af.mil/News/Article-Display/Article/4668794/department-of-the-air-force-redesignates-chief-data/)（12/04，7d 回補）：配合五角大廈 CDAO 改組為 Super Intelligence Office（SIO / `SI.mil`），空軍部同步更名為 Chief Data and Super Intelligence Office（CDSO）加速擊殺鏈與決策支援。
   - [NIST 加密安全研究影響聲明](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security)（12/03，7d 回補）與 [Zvi Mowshowitz PQC 解析](https://thezvi.substack.com/p/ai-makes-breakthroughs-in-cryptography)（12/07）：確認現網主流加密演算法尚未被破解，但 AI 數學分析進展迫使 NIST 預告提前淘汰傳統量子脆弱演算法。
2. **代理可靠度、系統工程與合規治理（Reliability & Agents）**：
   - [Latent Space：The Case for AI Systems Engineering](https://latent.space/p/aisys/)（12/06）：結合限制理論（ToC）與 Little's Law 拆解智慧／效率／上下文／吞吐量四維瓶頸；[Software Factory 實戰](https://www.michalprzadka.com/blog/factory-worker) 示範去除人工逐行審碼瓶頸後單客戶週均合併 250 筆 PR。
   - [Microsoft HR Frontier Tuning](https://www.microsoft.com/insidetrack/blog/tuning-ai-agents-for-complex-hr-work-at-microsoft/)（12/03，7d 回補）：第三方 A/B 測試顯示企業政策與評測環境調校使複雜任務成功率由 13% 躍升至 87%。
   - [AWS Assurance 全面上線](https://aws.amazon.com/blogs/security/announcing-the-general-availability-of-aws-assurance/)（12/01，7d 回補）：鎖定 Bedrock AgentCore 代理與動態雲端環境提供全時自動合規稽核（涵蓋 SOC 2、NIST 800-53 等 15+ 框架）。
   - [Ramp Glass 主動式代理架構](https://glass.ramp.com/news/table-stakes-for-proactive-agents)（12/07）：因顯式讚／倒讚率低於 3%，改採確定性閘門搭配人工編輯／核准等隱性訊號校準；[SaaStr AI SDR 翻車實錄](https://www.saastr.com/an-ai-sdr-vendor-sent-me-3-ai-sdr-emails-in-6-days-here-are-8-things-wrong-with-them/) 則歸納外聯代理 8 大狀態校驗與護欄缺失。
3. **雲端基建、產品生態與產業財務（Infra / Products / Finance）**：
   - **基建與協議**：[NVIDIA DSX 電網協同架構](https://blogs.nvidia.com/blog/grid-data-centers/)（7d 回補，0.5% 尖峰彈性降載估可釋出 100 GW 美國電網容量）、[Google Cloud 自癒網路 Protective ReRoute](https://cloud.google.com/blog/products/networking/inside-googles-self-healing-global-network-for-the-ai-era/)（7d 回補，最高降 84% 斷線時間）、[MCP Apps (SEP-1865) 與 Skills over MCP (SEP-2640)](https://danicat.dev/posts/the-death-and-rebirth-of-mcp/)、[Shopify BFCM 雙 CDN 13.1M req/s](https://shopify.engineering/bfcm-war-room) 與 [Chrome 3 月停止信任部分 ECDSA P-256 CA](https://arstechnica.com/security/2026/12/chrome-will-stop-trusting-popular-https-certificates-in-march/)。
   - **產品與財務**：[WSJ 揭露 NVIDIA 因內控重大缺失延後季度財報](https://www.wsj.com/finance/regulation/nvidia-delays-quarterly-report-due-to-material-weaknesses-in-internal-controls-4543b645)；[OpenAI 企業前沿推理週請求 7 個月增 3.5 倍](https://openai.com/index/the-demand-for-frontier-intelligence) 並傳於 IPO 前改以[時間折現營收為北極星指標](https://www.bloomberg.com/news/articles/2026-12-04/openai-tells-staff-to-target-revenue-as-north-star-before-ipo)；[Apple 研議 AI 代理商店與重塑 iOS](https://www.bloomberg.com/news/newsletters/2026-12-06/apple-discusses-ai-agent-app-store-exploring-leather-like-techwoven-replacement)；[24GB 單卡實測 Qwen3.8-27B 與 Inkling 2 Mini](https://www.potluria.com/blog/local-models-are-good-enough-now)；[Elad Gil 論資本與勞動互換](https://blog.eladgil.com/p/ai-is-making-capital-and-labor-interchangeable) 與 [Beehiiv 4.48 億次 AI 爬蟲流量結構衝擊](https://creatoreconomy.so/p/are-newsletters-dead-or-just-not)。
4. **Research Radar 雙軌新增論文（8 篇：Track A ×6 / Track B ×2）**：
   - **今日論文來源組成**：`Top Venue` ×2（`EACL 2026` ×1、`RSS 2026` ×1）、`arXiv` ×3、`Hugging Face` ×2、`alphaXiv` ×1。
   - **Top Venue 精選**：[EACL 2026 · COREA/RLCC](https://aclanthology.org/2026.eacl-long.208/)（信心校準之 SLM–LLM 級聯協作，ECE 降至 0.12 且 OOD 節省 16.8%–21.5% 成本）與 [RSS 2026 · Guaranteed IPP](https://roboticsproceedings.org/rss22/p183.html)（具數學保證後驗變異數上界之非凸障礙資訊路徑規劃，ASV/AUV 實測驗證）。
   - **Preprint 精選**：Track A 收錄 [Spectral-Adaptive Conformal Prediction (`2612.07719`)](https://arxiv.org/abs/2612.07719)（遙測感測器退化下免目標域樣本之 Mondrian CP 防護）、[Drone Geo-Loc under Temporal Drift (`2612.07281`)](https://arxiv.org/abs/2612.07281)（跨 30 年衛星圖庫時間漂移之 UAV 視覺定位與 LT-1652）、[Diagnosing Multi-Agent Coordination Failures (`2612.06884`)](https://arxiv.org/abs/2612.06884)（揭示計畫可見度與同步更新引發集體過衝／退縮）與 [MobileWorld-Safety (`2612.07271`)](https://huggingface.co/papers/2612.07271)（HF 15 upvotes，開源行動代理安全基準與執行期動作護欄）；Track B 收錄 [CoEvo-RSI (`2612.06756`)](https://www.alphaxiv.org/abs/2612.06756)（模型與執行介面長程交替共演化突破不相容瓶頸）與 [MiniMax Sparse Attention 2 (`2612.07395`)](https://huggingface.co/papers/2612.07395)（HF 43 upvotes，FP8 解碼 8× 加速與 KV-cache 壓縮 4×）。
5. **即將截止提醒（今日 12/07 截止與 12/09 活動）**：
   - **今日（12/07）截止**：[DIU Gauntlet II (`PROJ00725`)](https://www.diu.mil/work-with-us/submit-solution/PROJ00725)（23:59:59 EST，抗 EW/GPS 拒止自主打擊 UAS）與 [DARPA IMR (`DARPA-PS-26-138`)](https://www.darpa.mil/work-with-us/opportunities/darpa-ps-26-138)（14:00 ET，LLM 結合形式化驗證修復市場漏洞）。
   - **今日（12/07）報名截止／12/09 舉行**：[亞創中心「無人機模組技術產業交流會」](https://spacechiayi.tw/?p=4503)（台中集思新烏日會議中心，視覺導航模組與美臺 NDAA 共同研發）。

## 每日重點細節（依類別整理）
### 1. UAV / Defense AI 與即將截止提醒
- **台灣 MND/DIO（12/06）**：國防部副部長徐斯儉參訪 2026 MOA EXPO，實際體驗中科院 T112 步槍與刺針飛彈射擊訓練模擬器，並強調無人機輕量化、智慧飛控與酬載模組化發展（[mnd.gov.tw](https://www.mnd.gov.tw/news/mnd/88404)）。
- **美國 DoD/CDAO（12/04，7d 回補）**：美國空軍部將 CDAO 更名為 Chief Data and Super Intelligence Office（CDSO），與五角大廈推進 SIO（`SI.mil`）轉型一致（[af.mil](https://www.af.mil/News/Article-Display/Article/4668794/department-of-the-air-force-redesignates-chief-data/)）。
- **今日（12/07）截止案件**：`DIU Gauntlet II (PROJ00725)`（23:59:59 EST）、`DARPA IMR (DARPA-PS-26-138)`（14:00 ET）、`亞創中心 12/09 交流會報名`（[spacechiayi.tw](https://spacechiayi.tw/?p=4503)）。

### 2. AI Reliability / Eval 與代理系統工程
- **NIST（12/03，7d 回補）** & **Zvi（12/07）**：NIST 回應 Anthropic 與 NSA 研究，肯定現有 PQC 標準並預告提前淘汰傳統量子脆弱演算法；Zvi 補充說明現網加密演算法尚未實質遭破解。
- **Microsoft HR Frontier Tuning（12/03，7d 回補）**：企業 HR 複雜代理任務經 Frontier Tuning 封裝政策與評測環境後，第三方 A/B 實測成功率從 13% 升至 87%。
- **AWS Assurance（12/01，7d 回補）**：針對 Bedrock AgentCore 代理與動態雲端資源提供跨帳號持續合規稽核。
- **Latent Space / Software Factory / Ramp Glass / SaaStr / Will Larson**：系統工程四維瓶頸（ToC + Little's Law）、人工審碼瓶頸移除（週均 250 PR）、主動式代理隱性回饋校準與 AI SDR 外聯護欄失效實錄。

### 3. 企業與產品、Cloud / 基礎設施、產業財務
- **基礎設施**：NVIDIA DSX 電網協同資料中心（0.5% 尖峰彈性降載估釋放 100 GW）；Google Cloud 自癒全球網路 Protective ReRoute（降 84% 斷線時間）；MCP Apps（SEP-1865）與 Skills over MCP（SEP-2640）；Shopify BFCM 雙 CDN 13.1M req/s；Chrome 3 月停止信任部分 ECDSA P-256 CA。
- **產品與財務**：WSJ 揭 NVIDIA 因內控重大缺失延後季度財報；OpenAI 企業前沿推理週請求 7 個月增 3.5 倍、IPO 前改以時間折現營收為北極星指標；NVIDIA 釋出 CodonFM-5B；Apple 評估 AI 代理商店；24GB GPU 本地跑 Qwen3.8-27B；Android 18 Beta 1；Google Meet Video Recaps；Shopify 代理電商訂單增 3.3×；Beehiiv 4.48 億次 AI 爬蟲流量衝擊；Elad Gil 論資本與認知勞動互換；StartupCredits.fyi 530 萬美元補助彙整。

### 4. Research Radar（8 篇全文驗證論文）
- **Top Venue（2 篇）**：`EACL 2026` COREA/RLCC（`2026.eacl-long.208`）、`RSS 2026` Guaranteed IPP（`p183`）。
- **Track A Preprints（4 篇）**：`arXiv:2612.07719`、`arXiv:2612.07281`、`arXiv:2612.06884`、`HF:2612.07271`（Open Source）。
- **Track B Preprints（2 篇）**：`alphaXiv:2612.06756`、`HF:2612.07395`。
