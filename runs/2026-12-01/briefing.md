# 2026-12-01 daily-ai-info-hub 每日增量簡報（Delta · 36/36 完整版）

- **執行時間 (Cutoff)**：`2026-12-01T08:01:18-06:00`（America/Chicago / `14:01 UTC`）
- **設定版本**：`AGENTS.md` v1.4 / `config/AOS.md` v1.5
- **來源執行率**：`36 / 36`（`100.0%`；`26 success_results` / `10 success_empty` / `0 failed` / `0 not_queried`）
- **Venue Tracker 狀態**：公開即時檢查失敗（無法公開存取 `conference_tracker.md`），已明確回退使用 `config/venues.json`（`2026-11-01` 快照，26 個白名單頂會）。

## Executive Summary（整合 Gmail 電子報、GTC D.C. / re:Invent / 防務動態與雙軌論文雷達）
1. **前沿模型與安全治理**：
   - [Anthropic 發表 Claude Fable 5.2 與 Claude Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2)（12/01），鎖定高難度程式、金融與科學研究任務，並推出 GitHub PR 代理 [Claude Ship](https://claude.com/resources/articles/introducing-claude-ship) 與非同步雲端平行執行緒 Claude Projects。
   - [Dario Amodei 宣布延後下一代模型預訓練至少 6 週](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)（11/30），調動逾百名技術人員強化對齊與資安，並試行 14 天 RSI 內部等待期；另 [CIRG 評估報告](https://cirg.org/statements/1/) 指出 Anthropic 量子晶格演算法暫不威脅已部署 ML-KEM/ML-DSA。
2. **NVIDIA GTC D.C. 2026 與 AWS re:Invent 2026 基礎設施浪潮**：
   - **NVIDIA GTC D.C. 2026（12/01）**：攜手 SpaceX 推出抗輻射軌道算力平台 [Vera Rubin NVL72 Space Computing](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)、遙感地理空間代理工具 [GeoNeMo](https://blogs.nvidia.com/blog/geonemo-open-toolkit/)、開放模型風險基準 [Model Risk Bench](https://blogs.nvidia.com/blog/open-model-risk-management-framework/)、結盟 [Cerebras 加速代理推論](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)、無線 AI-RAN 物理感測 Aerial Sense 與地端安全執行環境 OpenShell。
   - **AWS re:Invent 2026（11/30–12/01）**：發布結合 LLM 與自動推理的除錯系統 [Project C2](https://aws.amazon.com/ai/agentic-ai/c2/)（於 22 個開源專案找出 800+ 競態漏洞）、新版 [AWS Amplify / Kiro / Strands Agents](https://aws.amazon.com/blogs/aws/aws-builds-new-paths-from-idea-to-app-for-developers/)、SageMaker AI Optimizer 與 EU AI Act FLOPs 追蹤器。
   - **Google Cloud & MCP 生態**：[Google Workspace MCP Server/CLI 正式 GA](https://workspaceupdates.googleblog.com/2026/11/mcp-servers-cli-standardized-usage-tiers-now-available.html)（2027 年 2 月起代理須全面改用 MCP/CLI），[GKE Agent Gateway](https://cloud.google.com/blog/products/networking/govern-ai-agents-for-gke-with-agent-gateway/) 與 ADK NL2SQL 評估指標同步上線；Safari 27 亦內建 `safaridriver` MCP。
3. **UAV 自主飛行、忠誠僚機與可靠度測試（Defense / Gov）**：
   - [DARPA Albatross](https://www.darpa.mil/news/2026/autonomous-soaring-flight-theory-to-reality)（11/30）以純軟體演算法讓 2m/4m 小型無人機自主利用熱氣流與山脊上升氣流滑翔，航程與滯空時間倍增並達 FAI 銀徽標準。
   - [USAF / AFRL YFQ-42A Vengeance](https://www.af.mil/News/Article-Display/Article/4661434/air-forces-yfq-42-vengeance-executes-live-fire-test/)（11/30）完成內置彈艙 AIM-120 實彈試射，並將於 12 月參與 Emerald Flag 自主整合演習。
   - [ARL-TR-10499](https://arl.devcom.army.mil/arlreport/arl-tr-10499/)（11/24）揭露大型語言模型在核能伽馬光譜分析中反覆出錯卻高度自信自評「完美」；[NIST SP 2400-801 草案](https://www.nist.gov/news-events/news/2026/11/towards-best-practices-evaluating-si-driven-uplift) 啟動能力提升評估標準公眾徵詢。
4. **Gmail 財經與供應鏈動態（財報狗 / TLDR / Latent Space）**：
   - [財報狗：Anthropic 揭露 9,009 億美元算力承諾與 810 億美元年化營收](https://statementdog.com/news/18181)；[輝達 GB300 現蹤上海資料中心牽出出口合規調查](https://statementdog.com/news/18180)（黃仁勳 12/1 閉門調查、12/3 參院作證）；[廣達法說預估 2027 AI 伺服器高雙位數成長](https://statementdog.com/analysis/2382/earnings-calls/4)。
   - Malspark 揭露 Hugging Face / Ollama 上 5 個含惡意聊天模板的 [GGUF 供應鏈風險](https://malspark.com/blog/malicious-gguf-models-hugging-face/)；Cisco 與 OpenAI 開源 eBPF 執行期防護代理 [Shirudo](https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2026/m11/cisco-and-openai-launch-shirudo-a-new-project-to-safeguard-agentic-ai.html)。
5. **Research Radar 雙軌新增論文（8 篇：Track A ×6 / Track B ×2）**：
   - **今日論文來源組成**：`Top Venue` ×2（`CVPR 2026` ×1、`EMNLP 2026` ×1）、`arXiv` ×3、`alphaXiv` ×1、`Hugging Face` ×2。
   - **Top Venue 精選**：[CVPR 2026 · Bearing-UAV (`arXiv:2603.22153`)](https://arxiv.org/abs/2603.22153) 以跨視角姿態回歸聯合估測 UAV 位置與航向角（8.61 m / 12.9° 誤差、133 ms 推論）；[EMNLP 2026 · Multi-Agent Debate Safety Eval](https://aclanthology.org/2026.emnlp-main.76/) 以 3 輪小模型多代理辯論在 46% 成本下逼近 GPT-4o 安全裁判一致性（κ=0.7331）。
   - **Preprint 精選**：Track A 收錄 [RELAY (`2611.37149`)](https://arxiv.org/abs/2611.37149)（多代理提前中止與視覺接力）、[PSPO (`2611.37158`)](https://arxiv.org/abs/2611.37158)（Brier Score 拆解修復 RL 過度銳化）、[RET (`2611.37159`)](https://arxiv.org/abs/2611.37159)（遞迴改進獎勵駭客零樣本表徵監控）、[Anytime-Valid Sequential Verification (`2611.34764`)](https://arxiv.org/abs/2611.34764)（感知不確定性導航減少 45.05% 掃描維持 100% 無碰撞）；Track B 收錄 [LoopTitan (`2611.34821`)](https://arxiv.org/abs/2611.34821) 與 [MarrBench (`2611.38006`)](https://arxiv.org/abs/2611.38006)。
6. **即將截止提醒（7 日內：12/01–12/08）**：
   - **12/01 今日截止**：[DARPA D2 Sprint Part 2](https://www.darpa.mil/research/challenges/d2)（戰場醫療 AI 決策支援，$1M 競賽）。
   - **12/07 截止**：[DARPA IMR (`DARPA-PS-26-138`)](https://www.darpa.mil/research/programs/intrinsic-market-resilience-imr)（14:00 ET，LLM 自動化與形式化市場漏洞修復）與 [DIU Extended Range Strike Gauntlet II (`PROJ00725`)](https://www.diu.mil/work-with-us/submit-solution/PROJ00725)（23:59 EST，最高 $500M，抗 EW/GPS 干擾自主打擊 UAS）。
