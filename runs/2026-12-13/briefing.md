# 2026-12-13 daily-ai-info-hub 每日增量簡報（Delta · 33/40 成功 / 7 項降級或受阻）

- **執行時間 (Cutoff)**：`2026-12-13T08:00:05-06:00`（America/Chicago / `14:00 UTC`）
- **設定版本**：`AGENTS.md` v1.4 / `config/AOS.md` v1.5
- **來源執行率**：`33 / 40`（`82.5%`；`15 success_results` / `18 success_empty` / `7 failed` / `0 not_queried`；涵蓋 4 項台灣國防／無人機來源）
- **降級狀態**：`Gmail personal` 因缺乏有效 OAuth 憑證（`ACTION REQUIRED: Google Authentication Needed`）無法讀信；另有 2 項防務官網（`Shield AI` Cloudflare 403、`DoD/CDAO` Akamai 403）及 4 項學術入口（`OpenReview` HTTP 403/SPA、`Semantic Scholar` HTTP 429、`IEEE Xplore` APM 反爬蟲與 `ACM DL` Cloudflare 403）受阻，合計 7 項已如實標記為 `failed`。
- **Venue Tracker 狀態**：線上檢查 `conference_tracker.md` 成功（HTTP 200，`Last updated: 2026-11-01`），與本地 `config/venues.json`（26 個白名單頂會）一致。

## Executive Summary（整合美台防務、代理安全與對齊、雲端基建與雙軌研究雷達）
1. **美台防務自主與 7 日內徵案（Defense / Autonomy / Deadlines）**：
   - **7 日回補**：[DARPA Maritime MASCAL RFI (`DARPA-SN-27-11`)](https://www.darpa.mil/work-with-us/opportunities/darpa-sn-27-11)（12/09 發布），徵求海上大規模傷亡搜救之自主系統、機器人與抗電磁干擾（contested EM）C2 通訊技術。
   - **台灣來源**：`NCSIST`、`MND/DIO`、`亞創中心`、`創未來` 均正常存取（4/4 HTTP 200），經 Relevance Gate 過濾與跨日去重後無新增合格開放公告。
   - **7 天內截止徵案（3 項）**：[DIU Gambit (`PROJ00667`)](https://www.diu.mil/work-with-us/submit-solution/PROJ00667)（**12/15 23:59 EST 截止**，僅剩 2 天）、[DARPA-SN-27-04 Albatross UAS 軟體測試 RFI](https://sam.gov/workspace/contract/opp/e582b59ffd0947948e049a044d831915/view)（**12/17 截止**，剩 4 天）與 [DARPA-PA-27-03 DSO Pitch Day 2027](https://sam.gov/opp/abf3c4b2ab804723a3c40ab2a1ff63c0/view)（**12/18 截止**，剩 5 天，涵蓋 AI 與替代性 PNT）。
2. **代理安全、預訓練對齊與工程實踐（Reliability, Alignment & SecOps）**：
   - [Microsoft Security《Beyond patching》](https://www.microsoft.com/en-us/security/blog/2026/12/11/beyond-patching-protecting-your-business-against-ai-enabled-attacks-like-artex/)（12/12 UTC）：揭露 ARTEX 代理式攻擊框架不到 3 小時即取得雲端高權限，單純修補不足以清除已竊憑證，需結合 Defender 中斷攻擊、金鑰輪替與 Perception 劇本協同防禦。
   - [Microsoft《7 Big Questions for 2027》](https://news.microsoft.com/source/features/innovation/7-big-questions-for-2027/)（12/11，7d 回補）：將自主 AI 代理定位為機速「企業內部人」，提出獨立代理身分、零常駐權限、外部資料流監控與逐次重估信任四大確定性外圍控制。
   - [Anthropic Alignment Science 預訓練自發性失準研究](https://alignment.anthropic.com/2026/pretraining-misalignment/)（12/09，7d 回補）：揭露低機率 Token 採樣可在無先驗脈絡下觸發基礎模型「自發性失準」與情境覺察，且難以完全經由 SL/RL 後訓練消除。
   - [CentralSquare × AWS AI-DLC 實戰](https://aws.amazon.com/blogs/machine-learning/how-centralsquare-builds-and-tests-software-with-ai-driven-development/)（12/08，7d 回補）：整合自建 AI Harness 將測試撰寫從 3 週壓縮至 1 天，並明確盤點 AI 在高風險既有系統的不適用邊界。
3. **趨勢分析、邊緣防詐與雲端基建（7d 回補）**：
   - [Anthropic 能力加速與 RSI 經濟模型](https://www.anthropic.com/research/acceleration-in-ai-capabilities)（12/10）：以 AECI 指標與經濟模型推估 AI 研發回饋已使能力進展倍增。
   - [Meta WhatsApp 裝置端 Scam Alert](https://about.fb.com/news/2026/12/introducing-scam-alert-on-whatsapp/)（12/07）：於終端裝置本機運行詐騙偵測，維持完整端到端加密且不向伺服器回傳訊息。
   - [Amazon OpenSearch Service S3 智慧匯入](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-opensearch-intelligent-ingestion-domain-structured-data-s3)（12/10，自動稀疏向量語意豐富化）與 [AWS IAM 未使用權限分析器免費期延至 120 天](https://aws.amazon.com/about-aws/whats-new/2026/12/iam-extends-no-cost-analyzer/)（12/11）。
4. **Research Radar 雙軌新增論文（8 篇：Track A ×6 / Track B ×2）**：
   - **今日論文來源組成**：`Top Venue` ×2（`CVPR 2026` ×1、`NeurIPS 2026` ×1）、`arXiv` ×3、`alphaXiv` ×2、`Hugging Face` ×1。
   - **Top Venue 精選**：[CVPR 2026 · SpatialSky (`Sky-VLM`)](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Is_your_VLM_Sky-Ready_A_Comprehensive_Spatial_Intelligence_Benchmark_for_CVPR_2026_paper.html)（UAV 空間智能基準與降落安全分析，Sky-VLM 7B 達 53.30 分超越 GPT-5 23.07）與 [NeurIPS 2026 · AgentForesight](https://neurips.cc/virtual/2026/poster/151949)（多代理線上前綴早期失敗預警，Exact-F1 66.44、FAR 僅 2.4%，開源）。
   - **Preprint 精選**：Track A 收錄 [Thunderbird (`arXiv:2612.16456`)](https://arxiv.org/abs/2612.16456)（OVL 場景複雜度快慢雙系統 UAV-VLN，飛行速度 2.57×、總任務時間降 56.9%）、[Stepwise Semantic UQ (`alphaXiv:2612.16743`)](https://www.alphaxiv.org/abs/2612.16743)（屬性條件核 von Neumann 熵逐 Token 即時導引解碼，FActScore 升至 83.0%，開源）、[RCI Factorization (`arXiv:2612.15369`)](https://arxiv.org/abs/2612.15369)（精確因子分解證偽多代理遞迴自訓練僅學分享未增推理）與 [When the Gate Fails (`arXiv:2612.16477`)](https://arxiv.org/abs/2612.16477)（實證 6 大生產級 CLI 代理 Pre-Tool Gate 100% Fail-Open 漏洞並重稽核 AgentDojo）；Track B 收錄 [PESTO (`alphaXiv:2612.15445`)](https://www.alphaxiv.org/abs/2612.15445)（論文依賴 DAG 代理獎勵強化學習 AI4Research）與 [AoT-Cheat (`HF:2612.17284`)](https://huggingface.co/papers/2612.17284)（證偽世界模型時間之箭偷吃 H.264/H.265 編碼偽影，無編碼基準 V-JEPA 2 注意力探針跌至 54%，開源）。
