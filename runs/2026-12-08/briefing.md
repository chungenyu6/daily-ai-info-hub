# 2026-12-08 daily-ai-info-hub 每日增量簡報（Delta · 33/40 成功 / 7 項降級或受阻）

- **執行時間 (Cutoff)**：`2026-12-08T08:00:10-06:00`（America/Chicago / `14:00 UTC`）
- **設定版本**：`AGENTS.md` v1.4 / `config/AOS.md` v1.5
- **來源執行率**：`33 / 40`（`82.5%`；`19 success_results` / `14 success_empty` / `7 failed` / `0 not_queried`；涵蓋 4 項台灣國防／無人機來源）
- **降級狀態**：`Gmail personal` 因缺乏有效 OAuth 憑證（需透過瀏覽器重新授權 Google Gmail）無法讀信；另有 2 項防務官網（`Shield AI`、`DoD/CDAO` 回傳 HTTP 403）及 4 項學術入口（`OpenReview` HTTP 403 / SPA 無摘要、`Semantic Scholar` HTTP 429 / 202 WAF、`IEEE Xplore` APM 反爬蟲與 `ACM DL` Cloudflare 403）無法驗證內容，合計 7 項已如實標記為 `failed`。
- **Venue Tracker 狀態**：線上檢查 `conference_tracker.md` 成功（HTTP 200，`Last updated: 2026-11-01`），與本地 `config/venues.json`（26 個白名單頂會）一致。

## Executive Summary（整合美台防務、代理安全治理、雲端基建與雙軌研究雷達）
1. **防務無人載具與美台動向（Defense / Autonomy）**：
   - [AeroVironment 獲美空軍 $12.93M 合約](https://www.avinc.com/2026/12/07/av-receives-nearly-13-million-u-s-air-force-award-for-laser-weapon-system/)（12/07）：為第 704 測試大隊交付具 AI 輔助目標偵測與追蹤能力的 LOCUST X3 高能雷射反無人機系統。
   - [DARPA STTR SCOPE（DPA27TZ03-DV001）](https://www.darpa.mil/work-with-us/opportunities/dpa27tz03-dv001)（12/02，7d 回補）：徵求在 DDIL 抗降級／干擾網路中運行之 ML 驅動 C2 語義通訊技術（2027-02-03 截止）。
   - **台灣 4 項來源**：`NCSIST`、`MND/DIO`、`Space ChiaYi (亞創中心)` 與 `Tron Future (創未來)` 均正常存取；經查工研院報名系統確認亞創中心 12/09 交流會已額滿截止報名，其餘無新增合格國防 AI 公告。
2. **代理安全、可靠度與治理架構（Reliability & Agents）**：
   - [Microsoft Brad Smith 呼籲聯邦 AI 安全立法](https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/)（12/08）：呼籲美國國會於 2027 上半年通過跨黨派 AI 安全法案，涵蓋危險能力紅線、政府安全評測與雲端業者 KYC 存取查驗。
   - [Meta ASEA 推論艦隊最佳化代理](https://engineering.fb.com/2026/12/07/ml-applications/from-domain-expertise-to-ai-agents-scaling-ads-inference-fleet-optimization-at-meta/)（12/07）：4 個月貢獻廣告推論 2/3 效率目標，並揭露「驗證而非探索已成為代理部署新瓶頸」。
   - [NVIDIA NeurIPS 2026 開源工具總覽](https://blogs.nvidia.com/blog/neurips-open-models-research/)（12/07）：釋出 Nemotron-Labs-Sigma 8B 區塊擴散模型與開源代理壓力測試框架 NeMo User Sim。
   - [Google Cloud BigQuery 資料代理 CI/CD 藍圖](https://cloud.google.com/blog/products/data-analytics/how-to-build-cicd-pipelines-for-bigquery-data-agents/)（12/07）：以聲明式 `config.json` + Git PR 審查與 Agent Registry 控管多環境部署與回滾。
   - [AWS AgentCore Gateway MCP 統一認證](https://aws.amazon.com/blogs/machine-learning/unify-multi-service-authentication-for-ai-agents-with-agentcore-gateway/) & [Splunk SecOps on AWS (Beta)](https://aws.amazon.com/blogs/security/introducing-splunk-secops-on-aws-agentic-secops-built-for-aws/)（12/07）：隔離多服務 OAuth/IAM 憑證存取並串接 Security Hub 實現代理式即時資安分診；[Microsoft Security CyberStrikeAI 威脅分析](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/)（12/01，7d 回補）揭露駭客以 AI 框架於 7 分鐘撈庫、13 分鐘植殼橫移。
3. **企業代理應用與雲端／後量子基礎設施（Enterprise & Cloud Infra）**：
   - **企業產品**：[Google Cloud Gemini 4 Hydrogen/Neon 採用數據](https://cloud.google.com/blog/products/ai-machine-learning/gemini-4-hydrogen-and-gemini-4-neon-on-google-cloud/)（12/08，逾 75% 請求啟用工具、Neon 成本降 50–80%）；[OpenAI × Millennium 多年期合作](https://openai.com/index/millennium-expands-openai-access)（12/08，擴大 ChatGPT、Codex 與 GPT-6 Astra / 6.2 Sol 導入）；[Meta Muse 個人代理登陸歐盟](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/)（12/07，獨立雲端 VM 隔離個資）。
   - **後量子安全與雲端基建**：[AWS KMS ML-KEM](https://aws.amazon.com/blogs/security/using-ml-kem-keys-in-aws-kms-to-replace-rsa-encryption/) 與 [Azure App Service/Functions 混合式後量子 TLS 1.3 (`X25519MLKEM768`) GA](https://azure.microsoft.com/updates?id=582748)（12/07）同日落地；[Meta 將 Velox 捐贈予 Linux 基金會](https://engineering.fb.com/2026/12/07/open-source/meta-is-contributing-velox-to-the-linux-foundation/)；[AWS SageMaker HyperPod (EKS) 原生整合 Studio](https://aws.amazon.com/blogs/machine-learning/introducing-training-model-deployment-and-observability-capabilities-for-sagemaker-hyperpod-eks-in-sagemaker-studio/) 與 [AgentCore + ElastiCache 多層快取 / bedrock-runtime Web Search](https://aws.amazon.com/blogs/machine-learning/high-performance-document-and-image-search-using-a-multi-tiered-cache-with-amazon-bedrock-agentcore-and-amazon-elasticache/)。
4. **Research Radar 雙軌新增論文（8 篇：Track A ×6 / Track B ×2）**：
   - **今日論文來源組成**：`Top Venue` ×2（`CVPR 2026` ×1、`EMNLP 2026` ×1）、`arXiv` ×2、`alphaXiv` ×3、`Hugging Face` ×1。
   - **Top Venue 精選**：[CVPR 2026 · PiLoT](https://openaccess.thecvf.com/content/CVPR2026/html/Cheng_PiLoT_Neural_Pixel-to-3D_Registration_for_UAV-based_Ego_and_Target_Geo-localization_CVPR_2026_paper.html)（無 GNSS/IMU 零樣本 sim-to-real、Jetson Orin 25+ FPS 即時像素對 3D 地理定位）與 [EMNLP 2026 · Trust Cascade through Provenance Erasure](https://aclanthology.org/2026.emnlp-main.1005/)（揭露多代理委派抹除來源導致安全崩壞並提零推論成本 TBA 防護，平均 93.67% 偵測率、0% 誤報）。
   - **Preprint 精選**：Track A 收錄 [MYCELIUM (`arXiv:2612.11671`)](https://arxiv.org/abs/2612.11671)（GPS 拒止樹冠下通訊感知無人機搜救閉式 rollout）、[LoTIS (`arXiv:2612.11599`)](https://arxiv.org/abs/2612.11599)（工具邊界可修復性不確定性路由，開源）、[TriCal (`alphaXiv:2612.11321`)](https://www.alphaxiv.org/abs/2612.11321)（非單調採樣共形風險控制，降 55%–90% 採樣數）與 [WHOA (`alphaXiv:2612.10746`)](https://www.alphaxiv.org/abs/2612.10746)（去中心化異質多代理拒答歸因與路由，開源）；Track B 收錄 [nanolize (`alphaXiv:2612.10354`)](https://www.alphaxiv.org/abs/2612.10354)（alphaXiv Hot #1，NVIDIA 多代理反作弊從頭重寫縮減 45.3%–58.8% token，開源）與 [LoopMax (`HF:2612.11533`)](https://huggingface.co/papers/2612.11533)（HF 40 upvotes，Looped Transformer 9.90× 推測解碼，開源）。
5. **即將截止提醒（7 天內開放徵案）**：
   - **明日截止（2026-12-09 23:59 EST 展延）**：[DIU Drone Dominance Gauntlet II (`PROJ00725`)](https://www.diu.mil/work-with-us/submit-solution/PROJ00725)（GPS 拒止／抗電戰遠程打擊無人機，已確認展延並仍開放）。
   - **12/15 截止（23:59 EST）**：[DIU Gambit (`PROJ00667`)](https://www.diu.mil/work-with-us/submit-solution/PROJ00667)（戰術邊緣資源最佳化運算與 DDIL 多域感測／SI-ML 編排層）。

## 每日重點細節（依類別整理）
### 1. UAV / Defense AI 與即將截止提醒
- **AeroVironment（12/07）**：獲美國空軍第 704 測試大隊 $12.93M 合約交付整合 AI 偵測追蹤之 LOCUST X3 雷射反無人機系統。
- **DARPA（12/02，7d 回補）**：STTR `SCOPE` (`DPA27TZ03-DV001`) 徵求抗 DDIL 干擾環境之 ML 驅動 C2 語義通訊。
- **DIU 截止追蹤**：`PROJ00725`（Gauntlet II 展延至 `12/09 23:59 EST`）、`PROJ00667`（Gambit 將於 `12/15 23:59 EST` 截止）。

### 2. AI Reliability / Eval、企業產品與雲端基礎設施
- **安全與治理**：Microsoft Brad Smith 發表 AI 安全立法白皮書；Meta ASEA 揭示「驗證已成代理部署新瓶頸」；NVIDIA 釋出 NeMo User Sim 與 Nemotron-Labs-Sigma；Google Cloud BigQuery 資料代理 CI/CD 藍圖；AWS AgentCore Gateway MCP 統一憑證隔離、Splunk SecOps on AWS；Microsoft Security 揭露 CyberStrikeAI 7 分鐘滲透案例。
- **產品與後量子基建**：Google Cloud Gemini 4 Hydrogen/Neon 企業實測；OpenAI × Millennium 金融合作；Meta Muse 登陸歐盟並以獨立 VM 隔離；AWS KMS ML-KEM 與 Azure App Service/Functions 混合式後量子 TLS 1.3 (`X25519MLKEM768`) GA；Meta 將 Velox 捐贈 Linux 基金會；SageMaker HyperPod EKS 整合 Studio 與 AgentCore+ElastiCache 多層快取。

### 3. Research Radar（8 篇全文驗證論文）
- **Top Venue（2 篇）**：`CVPR 2026` PiLoT（`CVPR2026:PiLoT-Cheng2026`）、`EMNLP 2026` Trust Cascade（`EMNLP2026:2026.emnlp-main.1005`）。
- **Track A Preprints（4 篇）**：`arXiv:2612.11671`（MYCELIUM）、`arXiv:2612.11599`（LoTIS，Open Source）、`alphaXiv:2612.11321`（TriCal）、`alphaXiv:2612.10746`（WHOA，Open Source）。
- **Track B Preprints（2 篇）**：`alphaXiv:2612.10354`（nanolize，Open Source）、`HF:2612.11533`（LoopMax，Open Source）。
