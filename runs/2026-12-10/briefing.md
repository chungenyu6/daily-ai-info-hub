# 2026-12-10 daily-ai-info-hub 每日增量簡報（Delta · 33/40 成功 / 7 項降級或受阻）

- **執行時間 (Cutoff)**：`2026-12-10T08:00:10-06:00`（America/Chicago / `14:00 UTC`）
- **設定版本**：`AGENTS.md` v1.4 / `config/AOS.md` v1.5
- **來源執行率**：`33 / 40`（`82.5%`；`21 success_results` / `12 success_empty` / `7 failed` / `0 not_queried`；涵蓋 4 項台灣國防／無人機來源）
- **降級狀態**：`Gmail personal` 因缺乏有效 OAuth 憑證（`ACTION REQUIRED: Google Authentication Needed`）無法讀信；另有 2 項防務官網（`Shield AI`、`DoD/CDAO` 直連回傳 HTTP 403）及 4 項學術入口（`OpenReview` HTTP 403 / SPA 無摘要、`Semantic Scholar` API HTTP 429 限流、`IEEE Xplore` APM 反爬蟲與 `ACM DL` Cloudflare 403）無法存取，合計 7 項已如實標記為 `failed`。
- **Venue Tracker 狀態**：線上檢查 `conference_tracker.md` 成功（HTTP 200，`Last updated: 2026-11-01`），與本地 `config/venues.json`（26 個白名單頂會）一致。

## Executive Summary（整合美台防務、代理安全治理、雲端基建與雙軌研究雷達）
1. **美台防務自主與聯邦安全標準（Defense / Autonomy / RMF）**：
   - [Lockheed Martin × OpenAI 擴大國安與工程協作](https://news.lockheedmartin.com/2026-12-10-Lockheed-Martin-and-OpenAI-Expand-Collaboration-to-Accelerate-Productivity-and-Support-National-Security)（12/10）：全公司導入 ChatGPT Desktop/Work/Codex，針對 F-35 感測器物理問題展開研究，並透過 LAIC 執行軍規受控環境模型評測。
   - [Palantir AIPCon 12 主權 AI 與作戰級營運發表](https://www.businesswire.com/news/home/20261210293500/en/A-New-Surge-of-Customers-Deliver-Sovereign-AI-at-Palantir-AIPCon-12)（12/10）：發布 Decision Models、Infinite Cognition、Apollo 與 Tabletop Data Center 邊緣地端方案，並攜手 [Thinking Machines Lab](https://www.businesswire.com/news/home/20261210962984/en/Palantir-and-Thinking-Machines-Lab-Partner-to-Enable-Commercial-Customers-to-Train-and-Own-Their-AI-Models) 整合 Inkling／Tinker 以 Ontology 決策軌跡微調並保有模型權重。
   - [NIST SI RMF 2.0 草案公開徵詢](https://www.nist.gov/news-events/news/2026/12/nist-drafts-updated-super-intelligence-risk-management-framework-seeks)（12/09）：首度納入代理式與生成式超智慧生命週期風險治理（12/15 說明會，徵詢至 2027-02-08）；台灣 4 項來源（`NCSIST`、`MND/DIO`、`亞創中心`、`創未來`）皆正常存取且無新增合格開放公告。
2. **代理安全治理、校準路由與強化學習基建（Reliability & Agents）**：
   - [Google Cloud ADK Decision Models API](https://cloud.google.com/blog/topics/developers-practitioners/decision-models-in-adk/)（12/10）：單次前向傳播輸出校準機率（Gemini Decision 1 準確率 99.4%、中位數 205 ms、$0.027/1K 呼叫），並全面開放 [Gemini 語意治理與 Verify AI C2PA 憑證 API](https://cloud.google.com/blog/products/ai-machine-learning/sharing-the-latest-updates-in-gemini-this-month/) 及 [OKF v0.3 + Apache Ossie](https://cloud.google.com/blog/products/data-analytics/using-okf-with-apache-ossie-to-model-business-metrics/) 指標語意建模。
   - [Anthropic 多代理政治經濟學治理研究](https://www.anthropic.com/research/multi-agent-governance)（12/09）：實證五類集體行動失靈並開源測試環境；同日將 Claude Enterprise Security Center／集中管理推向 GA 並支援 [Microsoft Purview MIP 敏感標籤](https://claude.com/resources/articles/microsoft-purview-sensitivity-labels)。
   - [Azure Foundry 託管 RL 訓練基礎設施（預覽）](https://techcommunity.microsoft.com/t5/microsoft-foundry-blog/rl-infrastructure-in-foundry-own-your-intelligence/ba-p/4580110)（12/09）；[AWS AgentCore Payments](https://aws.amazon.com/blogs/machine-learning/enable-safe-agentic-payments-through-your-agent-with-agentcore-payments/) 隔離支付憑證防提示注入與 [AWS Transform .NET 三層自動驗證](https://aws.amazon.com/about-aws/whats-new/2026/12/atx-dotnet-validation)；[OpenAI × Moonshot 暴力風險早期干預](https://openai.com/index/violence-interventions-in-chatgpt)。
3. **前沿產品、開源模型與雲端效能（Products & Cloud Infra）**：
   - **產品與模型**：[Google DeepMind AlphaFold Kinome](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/)（12/10，1.5 億預測＋Antigravity Science Skill）與 [Google AI Ultra 驅動第三方寫程式代理](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/)；[Anthropic Async Tools GA](https://claude.com/resources/articles/async-tools)；[Mazda × OpenAI Astra](https://openai.com/index/mazda-openai-automotive-design-astra) 實體工程模擬；[Meta FAIR Universal Brain Model & NeuralBench](https://github.com/facebookresearch/universal-brain) 開源；[Gemini Enterprise Agent 全球開放](https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent/)（300+ MCP）、[DoW GenAI.mil 週年](https://cloud.google.com/blog/topics/public-sector/one-year-of-gemini-on-genaimil/)（170 萬用戶／60 萬代理）與 [AWS Quick 語音對話預覽](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-quick-talk-preview/)。
   - **基礎設施**：[NVIDIA NCCL 2.32 執行期頻寬與 RAS 診斷](https://developer.nvidia.com/blog/solve-nccl-communication-issues-faster-with-runtime-diagnostics/)；[OpenAI 用水用電實測報告](https://openai.com/index/how-much-water-and-electricity-does-ai-use)；[Azure PostgreSQL 19 AI 擴充堆疊公開預覽](https://azure.microsoft.com/updates?id=582477)；[Meta AI Glasses 功耗遙測與 Perfetto 追蹤](https://engineering.fb.com/2026/12/09/production-engineering/battery-life-engineering-for-ai-glasses/)。
4. **Research Radar 雙軌新增論文（8 篇：Track A ×6 / Track B ×2）**：
   - **今日論文來源組成**：`Top Venue` ×2（`ICML 2026` ×1、`RSS 2026` ×1）、`arXiv` ×3、`alphaXiv` ×2、`Hugging Face` ×1。
   - **Top Venue 精選**：[ICML 2026 · The Value of Variance](https://proceedings.mlr.press/v306/tang26n.html)（多層行為不確定性與 UDPO 抑制辯論崩潰，GSM8K 68.4%→92.3%）與 [RSS 2026 · EigenSafe](https://roboticsproceedings.org/rss22/p146.html)（線性算子特徵譜機率安全評估與真機過濾）。
   - **Preprint 精選**：Track A 收錄 [THICKET (`arXiv:2612.14752`)](https://arxiv.org/abs/2612.14752)（GNSS 拒止密集林冠無人機主動感知與風險校準 NMPC，碰撞率降 66.7%）、[RSGeo (`arXiv:2612.15437`)](https://arxiv.org/abs/2612.15437)（空間可靠性自監督跨視角地理定位，CVUSA R@1 94.16%）、[SELECT TRUST (`arXiv:2612.14846`)](https://arxiv.org/abs/2612.14846)（揭示安全監控器跨模型／環境可移植性具方向反轉）與 [UQ Intervention Utility (`alphaXiv:2612.12373`)](https://www.alphaxiv.org/abs/2612.12373)（級聯雙側風險診斷修正淨增益 +16.4）；Track B 收錄 [LOrE (`alphaXiv:2612.13552`)](https://www.alphaxiv.org/abs/2612.13552)（alphaXiv Hot #3，多代理探索協調訓練突破 1M token 擴展，開源 Apache-2.0）與 [CausalViT (`HF:2612.11463`)](https://huggingface.co/papers/2612.11463)（HF 89 upvotes，4M token 加速 56.6× 恆定記憶體因果視覺編碼器）。
5. **即將截止提醒（7 天內開放徵案）**：
   - **12/15 截止（23:59 EST）**：[DIU Gambit (`PROJ00667`)](https://www.diu.mil/work-with-us/submit-solution/PROJ00667)（戰術邊緣資源最佳化運算與 DDIL 多域感測／SI-ML 編排層）。（註：原定 12/09 截止之 `DIU Gauntlet II PROJ00725` 已關閉並轉為 HTTP 404。）

## 每日重點細節（依類別整理）
### 1. UAV / Defense AI 與即將截止提醒
- **Lockheed Martin（12/10）**：擴大與 OpenAI 合作，全公司導入 ChatGPT Desktop/Work/Codex、展開 F-35 感測器物理研究並於 LAIC 執行軍規環境安全評測。
- **Palantir（12/10）**：AIPCon 12 展示 Sovereign AI、Decision Models、Infinite Cognition、Apollo 與 Tabletop Data Center 地端部署。
- **DIU 截止追蹤**：`PROJ00667`（Gambit 將於 `12/15 23:59 EST` 截止）；`PROJ00725`（Gauntlet II）已於 12/09 截止後關閉。

### 2. AI Reliability / Eval、企業產品與雲端基礎設施
- **安全治理與評測**：NIST SI RMF 2.0 草案徵詢、Google Cloud ADK Decision Models／Verify AI C2PA／OKF+Apache Ossie、Anthropic 多代理政治經濟治理／Purview MIP／Security Center GA、Palantir×Thinking Machines Lab（Inkling/Tinker）、Azure Foundry RL 基礎設施、AWS AgentCore Payments／Transform .NET 三層驗證、OpenAI×Moonshot 早期干預。
- **產品與基礎設施**：Google DeepMind AlphaFold Kinome（Antigravity Science Skill）與 AI Ultra 支援第三方代理、Anthropic Async Tools GA、OpenAI×Mazda Astra、Meta Universal Brain Model 與 AI Glasses 遙測、Gemini Enterprise Agent 全球開放與 DoW GenAI.mil 週年、AWS Quick 語音預覽、NVIDIA NCCL 2.32 RAS 診斷、OpenAI 用水用電實測、Azure PostgreSQL 19 AI 擴充堆疊。

### 3. Research Radar（8 篇全文驗證論文）
- **Top Venue（2 篇）**：`ICML 2026` The Value of Variance（`ICML2026:v306-tang26n`）、`RSS 2026` EigenSafe（`RSS2026:p146`）。
- **Track A Preprints（4 篇）**：`arXiv:2612.14752`（THICKET）、`arXiv:2612.15437`（RSGeo）、`arXiv:2612.14846`（SELECT TRUST）、`alphaXiv:2612.12373`（UQ Intervention Utility）。
- **Track B Preprints（2 篇）**：`alphaXiv:2612.13552`（LOrE，Open Source）、`HF:2612.11463`（CausalViT）。
