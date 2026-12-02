# 2026-12-02 daily-ai-info-hub 每日增量簡報（Delta · 34/36 成功 / 2 輔助庫受阻）

- **執行時間 (Cutoff)**：`2026-12-02T08:00:06-06:00`（America/Chicago / `14:00 UTC`）
- **設定版本**：`AGENTS.md` v1.4 / `config/AOS.md` v1.5
- **來源執行率**：`34 / 36`（`94.4%`；`25 success_results` / `9 success_empty` / `2 failed` / `0 not_queried`）
- **降級狀態**：輔助資料庫 `IEEE Xplore`（HTTP 418 反爬蟲）與 `ACM DL`（HTTP 403 封鎖）未取得可驗證論文頁面，已如實標記為 `failed`。
- **Venue Tracker 狀態**：線上檢查 `conference_tracker.md` 成功（HTTP 200，`Last updated: 2026-11-01`），與本地 `config/venues.json`（26 個白名單頂會）完全一致。

## Executive Summary（整合 Gmail 電子報、re:Invent / GTC D.C. 次波增量、防務自主系統與雙軌論文雷達）
1. **UAV、防務自主系統與實體 AI 安全（Defense / Physical AI）**：
   - [DEVCOM ARL 低成本可擴展無人機航電套件](https://arl.devcom.army.mil/news/army-research-helps-enable-scalable-lower-cost-drone-production/)（12/01）：於 AVAV 計畫將飛控與導航航電成本減半並於 MQM-170C 驗證轉入量產基線。
   - [AFRL / AFWERX TACFI C-sUAS](https://www.baseoperations.com/article/afwerx-tacfi-counter-suas-analytics)（12/01）：核定最高 200 萬美元合約支持 Base Operations 融合政府感測器與 OSINT 執行基地反小型無人機 AI 異常偵測與模式建模。
   - [Shield AI 分散式 VTOL 海上戰力專文](https://www.realcleardefense.com/us-navy/articles/fewer-aircraft-carrier-extensions-starts-with-more-airpower-options-2026-11-30)（11/30）：闡述於兩棲甲板部署 X-BAT 無跑道自主無人機紓解航艦延長部署壓力。
   - [NVIDIA IGX Thor IEC 61508 安全認證與人形機器人／世界模型](https://blogs.nvidia.com/blog/gtc-washington-dc-rev-lebaredian/)（12/01–02）：IGX Thor 獲 TÜV Rheinland 功能安全認證，並發表 [GR00T 2 與 Alpamayo 2 Edge](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)。
2. **AI 可靠度、安全防護與評測標準（Reliability & Assurance）**：
   - [Google Antigravity 科學文獻 Dataset Curator 與 Citation Checker](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/)（12/01）：自動萃取可溯源數據並查核引用論文內文是否邏輯支持論點，主動防堵幻覺引用。
   - [AWS Greenlight 與 CloudWatch Omni](https://aws.amazon.com/blogs/aws/aws-builds-for-more-ambitious-agents/)（12/01）：將企業政策編譯為模型外部執行的確定性自動推理護欄，並推出代理回歸測試。
   - [OpenAI Daybreak Cyber 進駐 Bedrock 與 AWS Continuum 跨雲盤點](https://openai.com/index/openai-aws-reinvent-2026)（12/01）：Daybreak 資安模型結合 [AWS Continuum](https://aws.amazon.com/blogs/aws/aws-is-making-a-higher-standard-of-security-possible/) 沙盒修補驗證與跨雲未註冊代理偵測、WAF MCP/A2A 防護及 AWS Assurance GA。
   - 跨社群評測動向：Artificial Analysis 安全指數顯示 Anthropic/Google 包辦前五且開放權重模型具對抗魯棒落差；[GitHub Copilot Code Review](https://github.blog/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/) 重構為異質多模型平行審查；[Belfort Bel-0](https://belfortlabs.com/blog/bel-0) 展示全程加密 Llama 3.1 8B 推論；[Kaggle Generalist Gaming Agents](https://www.kaggle.com/competitions/generalist-gaming-agent/overview) 啟動無暫停即時遊戲評測（$50K）。
3. **前沿開放模型、企業平台與雲端基礎設施（re:Invent / GTC D.C. / Gmail）**：
   - **開放權重與科學模型**：[Amazon Ergo](https://aws.amazon.com/blogs/aws/aws-builds-for-more-ambitious-agents/)（1.1T-A55B、1M context、DeepSWE 74.2%）、[NVIDIA Nemotron 4 與 8B 路由模型 Nemotron 3.5 Decision](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)、[Google DeepMind CellGemma](https://deepmind.google/blog/cellgemma-predicting-cell-responses-to-help-accelerate-cancer-research/)（Gemma 4 E4B 單卡細胞反應模擬並經濕實驗驗證）、Gemini 4 求解器證明 3D Hadwiger 猜想並通過 Lean 驗證。
   - **代理平台與工程實戰**：Amazon Bedrock Managed Agents for OpenAI 上線、OpenAI Codex Cloud 新增瀏覽器與 HIPAA；[Microsoft Foundry](https://techcommunity.microsoft.com/t5/microsoft-foundry-blog/claude-code-meets-microsoft-foundry-from-terminal-to-your-first/ba-p/4577461) 整合 Claude Code 與三種 Agent Harness 模式；[DoorDash DSG](https://www.marktechpost.com/2026/11/30/doordash-decoupled-search-grounding-mcp-gateway/) 以 MCP 搜尋閘道降成本 98%；[DeepSeek DeepInfer](https://github.com/deepseek-ai/DeepInfer) 開源昇騰推論引擎；HF `UltraTerminal`（2,597 環境）與 Astral `ty 1.0` 釋出。
   - **雲端算力與資料治理**：[AWS EC2 P7-VeraRubin](https://blogs.nvidia.com/blog/aws-vera-rubin-general-availability-amazon-ec2-agentic-physical-ai/) 正式 GA（效能 2.3x P6e-GB300）、Trainium3SR（2,200 tok/s）、AWS AI 成本治理面板；[Google Cloud BigQuery Document AI 與 AI.AGG()](https://cloud.google.com/blog/products/data-analytics/document-intelligence-in-bigquery-with-parse-chunk-and-search/) GA、跨雲語義 Context Set、GKE L4 診斷與 Gemini SecOps 319% ROI；[vLLM v0.34.0](https://x.com/vllm_project/status/2127556982983049541) 後綴解碼與 Prime Intellect 6x Mega MoE；[Palantir×FIS](https://www.businesswire.com/news/home/20261201012531/en/Palantir-and-FIS-Transform-Pharmaceutical-Manufacturing-with-AI-Powered-Intelligence) 五年 AIP 協議與 Cursor 更名 Grok Build。
4. **Gmail 財經與產業趨勢（財報狗 / TLDR / AINews）**：
   - [財報狗](https://statementdog.com/news/18197)：日月光 CPO 客戶超 3 家並維持 2027 年 5 億美元營收目標；FCC 核准 SpaceX 百萬衛星帶動低軌衛星台廠鏈；嵌入式 GPU 市場至 2030 年預估達 65.6 億美元。
   - [OpenAI 融資傳遇阻與單季虧損 135 億美元；川普政府研議入股 NVIDIA](https://www.bloomberg.com/news/articles/2026-12-01/trump-administration-weighs-taking-nvidia-stake)（黃仁勳向國會否認轉運/外洩）；[Ramp 企業支出數據](https://ramp.com/data/no-sign-of-autonomous-ai-in-spending-data)顯示尚無完全自主假日 AI 運轉跡象。
5. **Research Radar 雙軌新增論文（8 篇：Track A ×6 / Track B ×2）**：
   - **今日論文來源組成**：`Top Venue` ×2（`ICML 2026` ×1、`EMNLP 2026` ×1）、`arXiv` ×3、`alphaXiv` ×2、`Hugging Face` ×1。
   - **Top Venue 精選**：[ICML 2026 · SPUR (`PMLR v306`)](https://proceedings.mlr.press/v306/yan26u.html)（UAV 對 UAV 攔截尺度分區極小極大優化與不確定性梯度校正，Orin NX 達 87.77–121.07 FPS）；[EMNLP 2026 · Conformal Social Choice](https://aclanthology.org/2026.emnlp-main.830/)（以 Split Conformal Prediction 校準多代理辯論共識，於 α=0.05 攔截 81.9% 錯誤共識並提供人工升級閘門）。
   - **Preprint 精選**：Track A 收錄 [UAV-ON 2.0 (`2612.01021`)](https://arxiv.org/abs/2612.01021)（遮蔽與動態目標空中導航基準）、[ReliableSAM-RS (`2612.02047`)](https://arxiv.org/abs/2612.02047)（遙測遮罩風險感知修補）、[Help Is Not Always a Cost (`2612.01473`)](https://arxiv.org/abs/2612.01473)（邊緣 SLM 難度感知雲端委派 RL）、[EnterpriseSim (`2612.01881`)](https://arxiv.org/abs/2612.01881)（PostgreSQL 交易並發故障注入與不變量壓力測試）；Track B 收錄 [Freehand (`2612.02442`)](https://arxiv.org/abs/2612.02442)（極簡代理框架擊敗 11 項原廠框架）與 [Sampler Replay (`2611.41862`)](https://arxiv.org/abs/2611.41862)（解決 RLVR 訓練－推論不匹配）。
6. **即將截止提醒（7 日內：12/02–12/09）**：
   - **12/07 截止**：[DIU Extended Range Strike Gauntlet II (`PROJ00725`)](https://www.diu.mil/work-with-us/submit-solution/PROJ00725)（23:59:59 EST，最高 $500M，抗 EW/GPS 干擾自主打擊 UAS）與 [DARPA IMR (`DARPA-PS-26-138`)](https://www.darpa.mil/work-with-us/opportunities/darpa-ps-26-138)（14:00 ET，LLM 自動化與形式化市場漏洞修復）。
