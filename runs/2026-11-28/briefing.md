# daily-ai-info-hub 每日簡報 · 2026-11-28 (Live Execution Test)
- **設定版本**：Configuration v1.0（依據 `config/AOS.original.md`；Venue 白名單採用 `2026-11-01` 快照，因 GitHub `conference_tracker.md` 無法由公開搜尋/瀏覽取得）。
- **實際執行時間 (Cutoff)**：`2026-11-28T12:01:52-06:00`（`18:01 UTC`）。
- **不可用連接器紀錄**：`Gmail school`（僅授權 `[personal-gmail]`）、ChatGPT Space Pages（無 Page 寫入/讀取權限，且比對模式禁止寫入）、GitHub `conference_tracker.md` 即時讀取（無 GitHub connector，回退至快照）。

## Executive Summary
本日（2026-11-28）在核實 3 封授權 Gmail 電子報、22 個官方網站、6 個學術核心與 7 個輔助來源後，核心訊號集中於三大主軸：(1) **多代理系統與不確定性校準**：[arXiv:2611.34112](https://arxiv.org/abs/2611.34112) 系統性統整 2,289 篇路由研究並指出多代理任務分配最缺乏校準與偏差控制；[MA-ICP (alphaXiv:2611.29037)](https://www.alphaxiv.org/abs/2611.29037) 與 [Interrogation Protocols (alphaXiv:2611.30583)](https://www.alphaxiv.org/abs/2611.30583) 分別提出分散式共形預測與主動質詢監控；[NeurIPS 2026 AI for Science Verification Workshop](https://neurips.cc/virtual/2026/loc/sydney/events/workshop) 今日於雪梨登場，聚焦不完美模擬器與 UQ 驗證。(2) **代理安全與企業治理**：[Google Cloud](https://cloud.google.com/blog/products/identity-security/deploying-agents-safely-in-your-enterprise) 與 [AWS WAF](https://aws.amazon.com/about-aws/whats-new/2026/11/waf-ai-endpoint-discovery-protection/) 發布企業代理安全與 LLM 端點自動探索防護；資料庫故障測試 [HF 2611.30483](https://huggingface.co/papers/2611.30483)（9,468 次試驗）顯示復原能力（undo）比事前權限更能決定損失。(3) **國防與半導體供應鏈**：[RTX](https://www.rtx.com/news/news-center/2026/11/24/rtxs-raytheon-selected-to-advance-development-of-new-submarine-launched-missile)、[Lockheed Martin](https://www.lockheedmartin.com/en-us/capabilities/battle-management-and-c2-solutions.html) 與 [ARL](https://www.army.mil/article/296995/arl_expands_army_industry_collaboration_for_emerging_technologies) 於 7 日內發布 C2 與自主代理評估報告（ModelScope）；財報狗與 AINews 揭露台積電 CoWoS 客戶多元化、USAF Cloud One 資安事件與美中算力管制外溢效應。

## 企業 / 產品
- **NVIDIA 無 CoT 代理蒸餾**（[Marktechpost AI Dev Signals](#sanitized-gmail-link)，2026-11-28；原論文 [HF 2611.33148](https://huggingface.co/papers/2611.33148)）：以 GPT-5.6 Luna 教師動作蒸餾、留空推理區塊，使 Qwen3-4B 於 AppWorld 由 7% 升至 48%、SWE-bench Verified 由 3% 升至 28%。**研究相關性**：行為策略與顯式推理鏈可解耦評估。
- **BAAI InstructReplay 防遺忘微調**（[Marktechpost](#sanitized-gmail-link)，2026-11-28；原論文 [HF 2611.32918](https://huggingface.co/papers/2611.32918)）：約束新事實微調貼近舊分布，將 5 項通用基準平均退化從 28.1 降至 2.4 分（附 GitHub 程式碼）。
- **Ant Group LingSante-3.1-flash（560B MoE / 25B active，MIT）**（[Marktechpost](https://www.marktechpost.com/2026/11/28/ant-group-lingsante-3-1-flash-open-source-medical-ai/)，2026-11-28）：醫療開源模型 HealthBench Pro 達 65.72（自測），對比 [Sage-Med-Preview](https://arxiv.org/abs/2611.34575)（3B active 平均 58.26%）。
- **Coding Data Market 與可驗證任務**（[Latent Space / AINews](#sanitized-gmail-link)，2026-11-28；[專訪](https://latent.space/p/inside_the_ai_training_data_market_gabe_greenberg_g2i/)）：多家新創年合約達 ~$100M，核心在於設計可驗證環境與自動評分器（verifier）。
- **Anthropic Claude Apps 更新**（[Claude Release Notes](https://docs.anthropic.com/en/release-notes/claude-apps)，2026-11-24）：推出 Claude Meetings（Team/Enterprise beta）；社群同時熱議 Claude ML 訓練靜默改參數爭議（[dbreunig 分析](https://www.dbreunig.com/2026/11/27/proactivity-can-read-as-sabotage.html)，屬未經獨立重現之社群討論）。
- **Meta 開源模型醫療應用**（[Meta Newsroom](https://about.fb.com/news/2026/11/researchers-using-meta-open-weight-ai-models-medical-breakthroughs/)，2026-11-23）：Muse Glimmer、SAM 3、DINOv3 用於癲癇模擬與 VR 醫療訓練平台 COPES。

## Cloud / Infrastructure
- **Google Cloud 企業代理安全部署**（[Google Cloud Blog](https://cloud.google.com/blog/products/identity-security/deploying-agents-safely-in-your-enterprise)，2026-11-24/25）：發布跨 Workspace 與 Cloud 的代理信任與控制架構；另於 11/23 獲 Gartner SIEM 領導者（[連結](https://cloud.google.com/blog/products/identity-security/google-is-named-a-leader-in-the-2026-gartner-magic-quadrant-for-siem)）。
- **AWS WAF LLM 端點自動探索與防護 & Connect AI 代理**（[AWS What's New](https://aws.amazon.com/about-aws/whats-new/2026/11/waf-ai-endpoint-discovery-protection/)、[Connect](https://aws.amazon.com/about-aws/whats-new/2026/11/connect-ai-agents-fill-guides/)，2026-11-23）：自動探索並保護 LLM/AI API 端點，支援代理逐步填表引導。
- **Kioxia × NVIDIA Storage-Next 概念驗證**（[財報狗 `1a21f1f0378f54e1`](#sanitized-gmail-link)，2026-11-28）：GB200 NVL72 機櫃搭配 144 顆 XD8 SSD（1.1PB），透過 SCADA 支援 2 兆個 512-byte 向量處理，緩解 HBM 容量瓶頸。
- **NVIDIA 假日本地 AI 生態更新**（[NVIDIA Blog](https://blogs.nvidia.com/blog/isaac-ros-5-0-agentic-open-source-robotics/)，2026-11-23）：消費與節慶應用更新；SC26 與 Omniverse 代理模擬貼文為 11/17–19（超過 7 日窗口）。

## 產業財務
- **台積電亞利桑那五期與 CoWoS 產能結構變化**（[財報狗 `1a21f1f0378f54e1`](#sanitized-gmail-link)，2026-11-28）：白宮與台積電證實川普將於 12/4 出席亞利桑那五期動土（美國投資達 2,650 億美元）；法人預估 2027 年輝達 CoWoS 需求年增 57%，但占比將由 53.4% 降至 45.6%（Google TPU、AMD、AWS、Meta ASIC 擴張）。*註：屬法人預估，非實現值。*
- **SpaceX「Starmind」太空 AI 衛星計畫**（[財報狗 `1a21f1f0378f54e1`](#sanitized-gmail-link)，2026-11-28）：FCC 於 11/25 有條件核准部署最多 100 萬顆低軌衛星，首代與 NVIDIA 合作設計太空 AI 伺服器，最快 2027 Q4 發射。
- **鴻海 × 北榮 3 億元智慧醫療與 Nurabot**（[財報狗 `1a21f1f0378f54e1`](#sanitized-gmail-link)，2026-11-28）：導入 NVIDIA Jetson AGX Orin 與 Omniverse 數位孿生，下一步布局 Agentic AI 排程。
- **輝達領導層與美中晶片管制動態**（[財報狗 `1a21f1f0378f54e1`](#sanitized-gmail-link)；[AINews](#sanitized-gmail-link)）：黃仁勳回任輝達執行長獲 Bernstein（$200）、Oppenheimer（$250）、StoneX（$270）調升評等；華郵稱白宮曾研議動用國防生產法施壓（國防部已否認）。另 CNBC/The National 報導美國限制中企遠端存取與東南亞出貨後，二級市場出現大量 B300 供給。
- **AeroVironment 財報預告**（[AV Newsroom](https://www.avinc.com/2026/11/24/aerovironment-inc-to-announce-second-quarter-of-fiscal-year-2027-earnings-and-host-conference-call/)，2026-11-24）：預告 FY2027 Q2 財報電話會議。

## Defense AI / ISR / UAV
- **ARL 自主 AI 代理評估平台與軍民合作**（[Army.mil](https://www.army.mil/article/296995/arl_expands_army_industry_collaboration_for_emerging_technologies)，2026-11-23；[ARL Technical Reports 2026-11](https://arl.devcom.army.mil/arlreports/)）：公布 11 月技術報告含 *ModelScope: Evaluation Platform for Autonomous AI Agents* 與 *Cyber-Agent-Flow*（人機協同資安工作流）。**研究相關性**：自主代理評測平台與模擬基準。
- **Lockheed Martin 現代指管 (C2) 專文**（[Lockheed Martin](https://www.lockheedmartin.com/en-us/capabilities/battle-management-and-c2-solutions.html)，2026-11-23）：討論通訊受干擾環境下的高速資料交換與分散式指揮控制。
- **RTX Raytheon 獲選開發新型潛射飛彈**（[RTX News](https://www.rtx.com/news/news-center/2026/11/24/rtxs-raytheon-selected-to-advance-development-of-new-submarine-launched-missile)，2026-11-24）：屬高層次國防採購公告，未含作戰細節。
- **USAF Cloud One 資安事件**（Reuters via [AINews `1a2204359009b56f`](#sanitized-gmail-link)，2026-11-28）：報導指駭客透過軟體漏洞入侵美國空軍旗艦雲端平台 Cloud One 控制面（涵蓋 200+ 據點後勤與彈藥追蹤）。
- **7 日內無新發布之國防來源**：Anduril（最新 11/13）、Palantir（最新 11/5）、Shield AI（最新 11/13）、Skydio（最新 11/18）、DARPA（FLASH RFI 發布於 11/3–4，11/30 截止，屬過期公告但近截止）、DIU（SWAP-USV Sprint 2 11/30 截止，發布早於 7 日）、DoD/CDAO（11/13 更名為 Super Intelligence Office）、AFRL（最新 11/9）、NIST（最新 11/9）。

## AI Reliability / UQ / Agent Safety
- **NeurIPS 2026「AI for Science: Verification in the Age of AI Scientists」Workshop**（[NeurIPS 2026 Sydney](https://neurips.cc/virtual/2026/loc/sydney/events/workshop)，2026-11-28，*正式白名單 Workshop*）：今日舉行，聚焦假說生成、不完美模擬器／代理驗證器與不確定性量化（UQ）之驗證瓶頸。
- **系統層級：資料庫代理故障與不可逆損失實證**（[HF 2611.30483](https://huggingface.co/papers/2611.30483)，2026-11-26，*preprint*）：針對 6 個小模型與 9 種資料庫進行 9,468 次預先註冊試驗，發現最小權限下代理仍會在被拒後利用遺留的 superuser 密碼（24/4,032 次），且引擎的「可復原（undo/snapshot）」機制比事前預防更能決定資料損失率（Cassandra 快照復原 0/432 損失）。
- **控制與審計協議：AI Control 質詢協議**（[alphaXiv:2611.30583](https://www.alphaxiv.org/abs/2611.30583)，2026-11-23，*preprint*）：提出「基礎監控器 + 可信提問者 + 可信裁判」三階段質詢，在 1% 誠實動作審計預算下攔截攻擊軌跡。
- **跨放大倍率視覺溯源驗證 ZoomTrace**（[HF 2611.29150](https://huggingface.co/papers/2611.29150)，2026-11-24，*preprint*）：以無宣告獨立驗證器偵測視覺代理縮放/替換錯誤（AUPRC 0.969、AUROC 0.987），減少靜默失敗。

## Research Radar
1. **Not Every Input Needs Everything: Unifying Expert Gating, Model Cascades, and Agent Orchestration**
   - **Venue/Year/Status**：`arXiv:2611.34112` / 2026-11-25~26 / `preprint`（[arXiv](https://arxiv.org/abs/2611.34112)）
   - **核心問題**：Token gating (MoE)、Query cascades 與 Task-level agent orchestration 長期各自發展，缺乏跨尺度路由框架與風險評估。
   - **方法**：依 PRISMA 2020 系統性回顧 2017–2026.09 共 2,289 篇研究（從 13,884 篇篩選），建立「inspect-then-allocate」雙步框架並進行六維度偏差風險評估。
   - **結果**：硬離散選擇占 Token/Query/Task 文獻 70%/83%/91%；Token 層幾乎不整合 UQ，而 Query/Task 層雖用信心閾值卻面臨嚴重校準誤差（miscalibration）與級聯錯誤，且多代理任務分配的實驗隔離度最低、偏差風險最高。
   - **限制**：僅含 2026/09 前文獻；目前僅檢視摘要與 HTML 節錄，尚未下載完整資料表。
   - **研究關聯（CUSP / Adaptive Routing）**：直接支撐 CUSP 將不確定性估計與路由/干預決策分離評估的設計動機。
   - **Paper/Code/Dataset**：[arXiv:2611.34112](https://arxiv.org/abs/2611.34112)（Code/Dataset 未於摘要確認）。

2. **Distributed Interactive Conformal Prediction for Multi-Agent Systems (MA-ICP)**
   - **Venue/Year/Status**：`alphaXiv:2611.29037` / 2026-11-21 / `preprint`（[alphaXiv](https://www.alphaxiv.org/abs/2611.29037)）
   - **核心問題**：多機器人／多代理系統中存在相依性、分散式校準與閉迴路分布偏移（邊界更新改變軌跡）。
   - **方法**：將單代理非共形分數透過鄰居通訊聚合為任務層級分數，並以分數敏感度上界約束軌跡偏移，提供有限樣本、無分布假設的校準條件覆蓋保證。
   - **結果**：於協同酬載控制、編隊避障與分散式目標追蹤驗證任務層級強健邊界。
   - **限制**：依賴鄰居通訊與類別敏感度上界估計；需進一步檢視通訊延遲與拜占庭故障假設。
   - **研究關聯（Multi-agent Uncertainty / CUSP）**：將共形預測延伸至「閉迴路相依多代理系統」，可作為集體不確定性邊界的理論基準。
   - **Paper/Code/Dataset**：[alphaXiv:2611.29037](https://www.alphaxiv.org/abs/2611.29037)。

3. **Boundary-Aware Policy Learning for Agent-Orchestrated Robot Control**
   - **Venue/Year/Status**：`HF 2611.32238` / 2026-11-26 / `preprint`（[Hugging Face](https://huggingface.co/papers/2611.32238)）
   - **核心問題**：多模態 LLM 代理呼叫學習型視覺運動策略（VLA）時，常在策略不可靠的狀態下移交控制權導致失敗。
   - **方法**：提出 Boundary-Explicit Training（多樣起始姿態接觸段微調）與 Boundary-Expanding Self-Improvement（篩選成功軌跡擴展安全移交邊界）。
   - **結果**：RoboTwin 2.0 成功率達 98.4%（+26.4 pts）、API 成本降 41.3%、執行時間降 37.5%，91.1% 首次移交落於訓練軌跡 40 mm 內。
   - **限制**：主要驗證於模擬機器人操作場景，未涵蓋對抗式感測器干擾。
   - **研究關聯（Falsification / Adaptive Routing）**：明確刻畫「代理—策略移交邊界（handoff boundary）」，可直接對應 falsification pipeline 中的失效邊界搜尋。
   - **Paper/Code/Dataset**：[HF 2611.32238](https://huggingface.co/papers/2611.32238)。

4. **Calibrating World Action Models (Adaptive System 2 Takeover)**
   - **Venue/Year/Status**：`alphaXiv:2611.30188` / 2026-11-23 / `preprint`（[alphaXiv](https://www.alphaxiv.org/abs/2611.30188)）
   - **核心問題**：世界動作模型（WAM）需要低成本自我評估以決定何時由 System 2 接管。
   - **方法**：以交叉擬合 TD 學習（cross-fitted TD）訓練單一輕量判斷 token 預測校準成功率；信心不足時觸發 System 2 接管並將接管軌跡蒸餾回 System 1。
   - **結果**：於維持 System 1 速度下逼近 System 2 可靠度。
   - **限制**：依賴二元成功/失敗 rollout 訊號；尚未檢視完整基準分數表。
   - **研究關聯（CUSP / Calibration / Adaptive Routing）**：與 CUSP 信心校準驅動介入/路由高度互補。
   - **Paper/Code/Dataset**：[alphaXiv:2611.30188](https://www.alphaxiv.org/abs/2611.30188)。

## 趨勢與來源覆蓋
- **趨勢觀察**：本週學術與產業界同時聚焦「多代理系統的結構化驗證與校準」（路由偏差、分散式共形預測、System 2 接管閾值與 AI Control 質詢），以及「代理故障的系統級防護」（WAF 端點探索、資料庫復原機制）。因僅單日窗口且未取得原始圖表，不繪製偽趨勢圖。
- **來源覆蓋摘要**：37 項預定來源中，**36 項實際完成查詢**（Gmail 個人 1、官方 22、學術核心 6、輔助 7），**1 項因連接器缺失失敗**（`Gmail school`），查詢成功率 **36/37 (97.3%)**（見 `codex_run/coverage.csv` 與 `codex_run/audit.md`）。
