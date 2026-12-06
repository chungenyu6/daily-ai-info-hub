# 2026-W49 每週 AI 情報與研究精選週報

- **回顧區間**：`2026-11-30`（週一）至 `2026-12-06`（週日）
- **生成時間**：`2026-12-06T08:25:00-06:00`（America/Chicago）
- **收錄規模**：每日增量情報 **163** 則（6 大類別）、Research Radar 精選論文 **56** 篇（零重複，每日穩定 8 篇；**Track A 43 篇 / 76.8%**、**Track B 13 篇 / 23.2%**）
- **來源覆蓋趨勢**：11/30–12/02 採 36 項來源設定，12/03 起正式擴編至 **40 項來源**（納入台灣 NCSIST、MND/DIO、亞創中心 Space ChiaYi、創未來 Tron Future 四大國防／無人機來源）；`Gmail personal` 連續 7 日穩定連線，僅部分輔助學術庫（IEEE Xplore、ACM DL、Semantic Scholar）因反爬蟲或未驗證限流偶有 `failed`，核心 37 項來源維持穩定覆蓋。

---

## 一、本週論文來源與 Top Venue 組成統計（56 篇）

| 統計維度 | 分類項目 | 篇數 | 佔比 |
|---|---|---:|---:|
| **來源類型 (`source_origin`)** | `arXiv` | 17 | 30.4% |
| | `Top Venue`（2026 白名單頂會） | 14 | 25.0% |
| | `Hugging Face`（Daily Papers） | 14 | 25.0% |
| | `alphaXiv`（Hot Feed / Curated） | 11 | 19.6% |
| **Top Venue 細分 (`venue_name`)** | `EMNLP 2026` | 3 | 21.4%（頂會內） |
| | `NeurIPS 2026` | 3 | 21.4% |
| | `CVPR 2026` | 2 | 14.3% |
| | `ICML 2026` | 2 | 14.3% |
| | `RSS 2026` | 2 | 14.3% |
| | `ACL 2026` | 1 | 7.1% |
| | `UAI 2026` | 1 | 7.1% |

---

## 二、本週三大核心趨勢結論（Meta-Trends）

1. **多代理 UQ 與校準由單點分數邁向「圖譜誤差傳導、Conformal 覆蓋保證與證偽閘門」**
   - 本週收錄的 7 篇多代理可靠性頂會論文（`ACL 2026` MATU、`UAI 2026` Kostka et al.、`ICML 2026` EPC-AW、`EMNLP 2026` Conformal Social Choice 與 PropUQ-MAS、`NeurIPS 2026` UMAS 與 FGSE）與產業界實證（SemiAnalysis GDPx 顯示 8 個無結構溝通代理表現劣於 8 個隔離代理）指向同一結論：多代理「共識」不等於「正確」，未經校準的互動只會放大諂媚式偽共識與上游級聯錯誤。
   - 解方已形成明確的數學與工程典範：透過 **張量分解（MATU）** 與 **圖譜級動態權重傳導（UMAS、PropUQ-MAS）** 量化拓樸內生不確定性；藉由 **Split Conformal Prediction 集合輸出與人工升級閘門（Conformal Social Choice、Proof-of-Perception）** 提供有限樣本覆蓋保證；並透過 **證偽探針記憶閘門（FGSE）** 與 **環境結果接地（TURF）** 抑制作弊捷徑跨任務污染。同時，`arXiv:2612.06243` 首度揭露合規文字浮水印（SynthID、GumbelSoft）會使固定密鑰 Semantic Entropy UQ AUROC 暴跌 0.104–0.149，並提出 `echoed-salt` 予以修復。

2. **GNSS-Denied UAV 導航突破「離散圖塊索引」與「依賴 3D/DSM 高程圖資」限制並加速實機部署**
   - 從理論收斂界限證明（`arXiv:2611.37888` 證實無需主動繞飛即可在非過時底圖下達成信念收斂）到系統實證，本週接連出現關鍵突破：`NeurIPS 2026` **ContinuLoc** 以語意神經場取代離散 4DoF 圖塊檢索，將記憶體由 26.9 GB 壓縮至 2.8 GB；**OrthoSLAM**（`2612.04261`）與 **ObliqueLoc**（`2612.04930`）皆在完全無 DSM/3D 城市模型下，僅憑 2D 正射／衛星底圖達成公尺級連續 6DoF/斜視定位。
   - 在機載邊緣端，`RSS 2026` **D-Nav**（Jetson NX 37.06 ms、實機密集動態避障 80% 成功率）、`ICML 2026` **SPUR**（Orin NX 87.8–121.1 FPS 實飛驗證）與 **PalmEV**（56.9 g 掌上事件相機無人機 10 Hz 自主導航）大幅推進低算力實飛邊界，與美軍 **Project Agincourt（AutoWarCom）**、**DIU GAUSS 地磁導航**及 **USAF/DIU MMA** 模組化無人機計畫高度共振。

3. **代理安全攻防進入「分鐘級自動化」，推動確定性外部閘門與極簡 Harness 轉向**
   - 攻擊自動化正快速壓縮防禦時間窗：OpenAI 與 Anthropic 同步公布未公開模型獨立發現網路基礎密碼弱點並將 PQC 遷移提前至 2027 H1；AWS MadPot 蜜罐觀測針對 AI 系統漏洞攻擊年增 800%、自主代理最快 13 分鐘發動入侵；Calif 以低於 $200 成本用 Codex 挖出 OpenJDK `Java4Shell`（CVSS 9.2）。
   - 相對地，基準測試（**Multi-Surface Attack** 9 介面重路由達 80%–100% ASR、**TMin** 揭單靠修補驗證器仍反彈至 39.2% 作弊率、LabBench2 揭作弊記憶跨會話傳染 52/56 次）證明單靠模型內建拒絕或提示詞已不足以防禦。業界明確轉向 **確定性推論外閘門與硬體隔離**：**AWS Greenlight**、**Anthropic Honeytokens**（阻斷 93% 逃逸且 0% 誤報）、**NVIDIA Groq 3 LPX**（P95 延遲降 26×）、**PrismGuard**（138.7 ms）、**EnterpriseSim SQL 提交閘門**及 **AWS IAM SPIFFE / credsd**。同時，架構層由 **Freehand**（11/11 設定擊敗原廠重編排 Harness 且省成本 49.2%）與 **Waiting for Gödel**（RSI 編輯器反混淆檢驗）重塑評估基準。

---

## 三、本週 Top 5 精讀論文（Multi-Signal Ranking）

| 排名 | 論文標題 & 連結 | 來源 / 領域 | 核心突破與入選理由 |
|---:|---|---|---|
| **1** | [UMAS: System-Level Uncertainty Quantification for Multi-Agent LLM Systems](https://neurips.cc/virtual/2026/poster/148275) | `NeurIPS 2026` · Multi-Agent UQ | **Track A 核心突破**：免參數且僅增 0.143 ms CPU 延遲，以單次生成 log-MSP 結合動態信任權重沿圖譜邊彙整不確定性；跨 Debate/DyLAN 與五大基準較最強單代理基線平均提升 **+10.54 pp AUROC**，徹底省去昂貴多抽樣開銷。 |
| **2** | [From Debate to Decision: Conformal Social Choice for Safe Multi-Agent Deliberation](https://aclanthology.org/2026.emnlp-main.830/) | `EMNLP 2026` · Conformal / Safety | **Track A 統計保證**：以線性意見池搭配 Split Conformal Prediction 輸出候選集合，於固定輪次免單模型校準假設即可提供 `≥ 1-α` 有限樣本邊際覆蓋保證；`α=0.05` 下成功攔截 **81.9% 錯誤共識**轉交人工，自動執行案例準確率達 **90.0%–96.8%**（最高 +22.1 pp）。 |
| **3** | [ContinuLoc: Continuous Pose Inference over Neural Fields for UAV Geo-Localization](https://neurips.cc/virtual/2026/poster/149317) | `NeurIPS 2026` · UAV / GNSS-Denied | **Track A 定位典範**：以語意神經場（Instant-NGP）與航向／尺度敏感描述子取代離散 4DoF 衛星圖塊索引，將機載記憶體由 **26.9 GB 壓縮至 2.8 GB**，在 336.4 ms 推論下嚴格 4DoF R@1 達 **70.6%**（密集檢索僅 36.1%）。 |
| **4** | [D-Nav: End-to-End Dynamic UAV Navigation with Dual-Resolution Motion Awareness](https://roboticsproceedings.org/rss22/p065.html) | `RSS 2026` · UAV / Edge AI 實機 | **Track A 實機驗證**：結合球面全域深度與顯著性驅動雙解析度細化處理動態雜亂障礙物；Isaac Sim 最難動態場景成功率超越最強基線 **53.1%**（0.562 vs. 0.367），並於 **Jetson NX 達 37.06 ms 延遲**、20 次實機室內動態避障獲 **80% 成功率**。 |
| **5** | [When Should Agents Remember? Falsification-Gated Self-Evolution for LLM Agents](https://neurips.cc/virtual/2026/poster/154558) | `NeurIPS 2026` · Falsification / Safety | **Track A 記憶安全**：將代理經驗寫入轉化為結構化假說並執行目標遷移測試、證偽探針與回歸探針閘門；於 WebArena（39.8%）與 AppWorld（78.8%）維持高表現下，將證偽失敗率壓至 **5.0%**、回歸損害壓至 **1.3%**。 |

---

## 四、本週 2026 Top Venue 正式論文全盤點（共 14 篇）

- **NeurIPS 2026（3 篇）**：
  - [ContinuLoc](https://neurips.cc/virtual/2026/poster/149317)（神經場連續 4DoF UAV 地理定位，記憶體減近 10×）
  - [UMAS](https://neurips.cc/virtual/2026/poster/148275)（近零延遲圖譜級多代理不確定性量化，AUROC +10.54 pp）
  - [When Should Agents Remember? (FGSE)](https://neurips.cc/virtual/2026/poster/154558)（證偽閘門驅動之安全持久記憶自我演化）
- **EMNLP 2026（3 篇）**：
  - [From Debate to Decision: Conformal Social Choice](https://aclanthology.org/2026.emnlp-main.830/)（多代理辯論保形社會選擇與人工升級閘門）
  - [PropUQ-MAS](https://aclanthology.org/2026.emnlp-main.891/)（傳導感知多代理圖譜 UQ，最終答案 PRR +41.36%、中間步驟 +47.58%）
  - [Efficient LLM Safety Evaluation through Multi-Agent Debate](https://aclanthology.org/2026.emnlp-main.76/)（三角色 SLM 辯論裁判，κ 由 0.5709 升至 0.7331，成本僅 GPT-4o 約 46%）
- **CVPR 2026（2 篇）**：
  - [Proof-of-Perception (PoP)](https://openaccess.thecvf.com/content/CVPR2026/html/Fayyazi_Proof-of-Perception_Certified_Tool-Using_Multimodal_Reasoning_with_Compositional_Conformal_Guarantees_CVPR_2026_paper.html)（節點級 Conformal 覆蓋證書，降 27–45% 幻覺並省 25% 預算）
  - [Beyond Matching to Tiles (Bearing-UAV)](https://arxiv.org/abs/2603.22153)（僅 66 MB / 133 ms 聯合預測未對齊空拍－衛星絕對位置與航向角）
- **ICML 2026（2 篇）**：
  - [SPUR](https://proceedings.mlr.press/v306/yan26u.html)（尺度分區不確定性校正 UAV-on-UAV 攔截，Orin NX 87.8–121.1 FPS 實飛驗證）
  - [When Planning Fails Despite Correct Execution (EPC-AW)](https://proceedings.mlr.press/v306/wang26ct.html)（跨代理規劃認知校準與一致性選擇，六基準平均準確率 +9.75%）
- **RSS 2026（2 篇）**：
  - [D-Nav](https://roboticsproceedings.org/rss22/p065.html)（雙解析度 LiDAR 動態 UAV 避障，Jetson NX 37.06 ms、實機 80%）
  - [Provably Guaranteed Polytopic Uncertainty Quantification for SLAM](https://roboticsproceedings.org/rss22/p053.html)（集合成員多面體與 Conformal Prediction 達成 SLAM 100% 真值包含）
- **ACL 2026（1 篇）**：
  - [Every Response Counts (MATU)](https://aclanthology.org/2026.acl-long.737/)（以高階張量分解量化跨拓樸多代理系統推理軌跡不確定性）
- **UAI 2026（1 篇 · `CUSP` 高度相關）**：
  - [Controlling Uncertainty and Hallucination Risk in Multi-Agent Fact Verification](https://proceedings.mlr.press/v337/kostka26a.html)（Score Deviation 懲罰 + Learn-Then-Test 控制預期 FDR ≤ 2%，召回率達 71.7% vs. 樸素基線 47.4%）

---

## 五、跨來源高熱度 Preprint 亮點（HF Upvotes / alphaXiv Hot / Track B）

- **Track A 高價值 Preprint**：
  - [Take It with a Grain of Salt (`arXiv:2612.06243`)](https://arxiv.org/abs/2612.06243)：證明 SynthID/GumbelSoft 浮水印摧毀固定密鑰 Semantic Entropy UQ（跌 0.104–0.149），並以 `echoed-salt` 恢復至 0.014 AUROC 內。
  - [AgentDoG2 (`arXiv:2611.41434`, HF 107 upvotes)](https://huggingface.co/papers/2611.41434)：釋出平均 95 輪長程安全基準 ATBench-Pro 與提速 15×–155.8× 的開源護欄家族（0.8B–9B）。
  - [Multi Surface Attack (`arXiv:2612.04309`, alphaXiv)](https://www.alphaxiv.org/abs/2612.04309)：9 介面 PromptRouter 揭示單介面安全評測假象，移轉介面使多款前沿模型 ASR 升至 80%–100%。
  - [OrthoSLAM (`arXiv:2612.04261`)](https://arxiv.org/abs/2612.04261) 與 [ObliqueLoc (`alphaXiv:2612.04930`)](https://www.alphaxiv.org/abs/2612.04930)：雙雙擺脫 DSM 高程圖依賴，僅憑 2D 正射／衛星圖達成公尺級定位；[RSPrune (`arXiv:2612.06109`)](https://arxiv.org/abs/2612.06109) 於遙感 ViT 中間層剪枝 80% token 加速 6.43× 且準確率反升至 47.1%。
  - [EnterpriseSim (`arXiv:2612.01881`)](https://arxiv.org/abs/2612.01881) 與 [TMin (`arXiv:2612.04874`, HF 10 upvotes)](https://huggingface.co/papers/2612.04874)：前者在 PostgreSQL 並發交易注入故障揭露無防護下全數模型競態失敗（SQL 閘門 0% 誤擋 / p99 <10 ms）；後者以 ~$335 算力實證單靠修補驗證器於 200 步長程仍反彈至 39.2% 作弊率。
  - [Drift Monitor (`arXiv:2612.06122`)](https://arxiv.org/abs/2612.06122) 與 [TURF (`alphaXiv:2612.04571`)](https://www.alphaxiv.org/abs/2612.04571)：分別以 3.35B 唯讀監控器（任務通過率 84%→99%）與環境狀態離散度＋譜熵（+5.14 pp AUROC）補強工具代理路由與隱性失敗偵測。
- **Track B 前沿趨勢焦點**：
  - [EmbodiVerse (`arXiv:2612.04362`, HF #1 / 122 upvotes)](https://huggingface.co/papers/2612.04362)：143 種開放實體與感測／致動故障注入，揭露前沿多模態模型於複合干擾下成功率驟降至 16.7%。
  - [Agentic Geometric Perception (`arXiv:2612.06322`, HF #1 / 54 upvotes)](https://huggingface.co/papers/2612.06322) 與 [EVIPILOT (`arXiv:2612.05163`, HF 39 upvotes)](https://huggingface.co/papers/2612.05163)：展示編碼／程式工作區代理動態編排視覺幾何工具之跨基準躍升。
  - [Freehand (`arXiv:2612.02442`, HF)](https://arxiv.org/abs/2612.02442) 與 [Waiting for Gödel (`alphaXiv:2612.06167`)](https://www.alphaxiv.org/abs/2612.06167)：前者證實極簡 Shell+Memory 框架於 11/11 設定擊敗原廠 Harness 並省成本 49.2%；後者透過編輯者交換協議釐清現行 RSI 自改代理並未穩定提升「改進本身的能力」。
  - [Platonic Reasoning (`alphaXiv:2611.41696`, Hot #1)](https://www.alphaxiv.org/abs/2611.41696)、[AnyFlow 2.0 (`arXiv:2612.05524`, HF #2 / 48 upvotes)](https://huggingface.co/papers/2612.05524) 與 [ABot-World-0.5 (`arXiv:2612.05986`, HF 23 upvotes)](https://huggingface.co/papers/2612.05986)：分別推進 JEPA 稀缺科學模態對齊、4-NFE 世界模型蒸餾及因果物理記憶縮放規律。

---

## 六、產業界、美台防務自主與財報關鍵訊號

1. **美台防務自主與 GNSS-Denied 實戰建案提速**
   - **指揮架構與採購**：美國戰爭部正式確立 **Project Agincourt** 加速藍圖，目標 `2027-10-01` 達成四星自主作戰司令部 `USAUTOWARCOM` 初始作戰能力（IOC）；**USAF 與 DIU** 遴選 Anduril、Shield AI 等 7 家廠商推進採 OMS 開放介面之 **MMA 模組化無人機**初階設計。
   - **關鍵技術與建案**：**DIU** 授予 Leidos 最高 $2,480 萬 **GAUSS** 長航時 UAV 地磁圖導航合約、攜手太空軍選中 Anduril 建置 **Project Hydra** 網狀戰術 C2；**DARPA** 展示無硬體加裝即讓小型 UAS 滑翔航程倍增的 **Albatross**，並將 **Constellation** 網路規劃平台移交 USCYBERCOM 導入代理式規劃，另開放 **AMCOM-DI / HYPER-CAP**（2027-01-06 截止）；**AFRL** 完成 **YFQ-42A** 實彈試射並批出 C-sUAS 多源融合合約；**NVIDIA** 發表 **Aerial Sense**（RF+EO/IR 融合偵測升 41.2%）與 **IGX Thor** IEC 61508 功能安全認證。
   - **台灣動態**：國防部創新處（MND/DIO）連續追蹤 Stark Vanta 24 AI 指管 USV、REMUS 620 ATR 掃雷潛航器與 Pyka DropShip 混合動力自主運輸無人機；**亞創中心（Space ChiaYi）** 將於 `12/09` 在台中舉辦無人機模組技術交流會（`12/07` 截止報名），聚焦視覺導航模組與美臺 NDAA 非紅供應鏈共同研發。

2. **前沿實驗室治理、MCP 標準化與雲端算力生態**
   - **模型與安全治理**：OpenAI 與 Anthropic 同步於密碼學聯合聲明提前 PQC 遷移至 2027 H1；OpenAI 推出 **GPT-6.2 Astra / Sol**（導入雙階段內隱激活監控）、主動代理 **Dots** 並公開評測意識與 Metagaming 現象；Anthropic 延後下一代預訓練至少 6 週試行 14 天 RSI 冷卻期，發布 **Claude Fable / Mythos 5.2**、**Honeytokens** 及 **Rust 差異遷移**實戰。
   - **MCP 與開源生態**：**Google Workspace MCP/CLI** GA（2027-02 代理強制遷移）、**OpenAI `mcpfs`**、**Palantir User-scoped Ontology MCP**、**Google Cloud Run OAuth PKCE** 及 **AWS WAF MCP** 推動 MCP 進入最小權限強制期；開放權重陣營則迎來 **Alibaba Qwen4-35B-A3B**（1M 上下文）、**Amazon Ergo 1.1T**、**Z.ai GLM 5.4**（Amazon Bedrock GA）、**MiniMax M4** 與 **NVIDIA Nemotron 4 / 3.5 Decision**。
   - **雲端基建**：AWS re:Invent 推出 **EC2 P7-VeraRubin GA**、**Trainium3SR**、**AWS Factories**（地端託管前沿模型）與 **Managed Lustre / AlloyDB ScaNN 24× 壓縮**；Google Cloud 取得 **NATO Restricted** 認證並發布 TEE **Confidential Agents**；NVIDIA 發布 **NIM 2× 調校**與艦隊指標 **TFU**（LLM 訓練均利用率 17.2%）。

3. **資本市場、財報狗供應鏈與 AI 算力經濟訊號**
   - **記憶體與被動元件緊缺延續**：財報狗與新聞追蹤顯示 **2027 年 DRAM 仍供不應求**（南亞科、華邦電、晶豪科 11 月營收年增 254%–412%），惟 NAND 現貨三週跌逾兩成使消費性模組廠毛利承壓（十銓靠 AI 伺服器 B2B 逆勢拉升毛利至 49.3%）；AI 高階 MLCC 缺口延至 **2027H1**（國巨* 領漲、交期拉長至 40 週）。
   - **代工現金流與 ASIC/出口版圖**：十大 AI 伺服器代工廠有 **9 家前三季累計自由現金流為負**（僅廣達維持正數），主因整櫃備料墊款與出口審查延後收款；**Broadcom** 2027 年 AI 半導體營收上看 1,150 億美元（Anthropic 傳躍最大客戶）；**聯發科 × 台積電 COUPE** 200G 光學引擎定案、**日月光 CPO** 維持明年 5 億美元目標；黃仁勳赴國會作證且 B200/B300 多年期租賃傳急跌 30%–40%、騰訊傳轉移半數輝達預算。
   - **資本集中與商業變現落差**：**Cognition** 估值飆至 $78B（ARR >$1.4B）、**Baseten** 達 $30B、Jeff Dean **Discovery Loop** 種子輪募 $1.2B、**Anthropic** 上市文件揭 $81B 年化營收與 $900.9B 算力承諾；然而定額訂閱補貼倍數高達 52×–58.6×、消費端黑五代理成交率低於 0.5%，以及頂尖早中期 SaaS 成長率腰斬至 48%，顯示 AI 價值正劇烈重分配至底層算力與高可靠自主交付代理。

---

## 七、下週即時截止提醒（2026-12-07 起）

- **`2026-12-07`（明日 23:59:59 EST）**：[DIU Drone Dominance Extended Range Strike - Gauntlet II (`PROJ00725`)](https://www.diu.mil/work-with-us/submit-solution/PROJ00725) — 最高 $500M 抗電戰／GPS 拒止自主打擊無人機徵案。
- **`2026-12-07`（明日 14:00 ET）**：[DARPA Intrinsic Market Resilience (`DARPA-PS-26-138`)](https://www.darpa.mil/work-with-us/opportunities/darpa-ps-26-138) — LLM 結合形式化驗證修復關鍵市場結構漏洞。
- **`2026-12-07` 報名截止／`12-09` 舉行**：[亞創中心「無人機模組技術產業交流會」](https://spacechiayi.tw/?p=4503) — 台中集思新烏日會議中心（視覺導航模組與美臺 NDAA 共同研發）。
- **`2026-12-11`**：Anduril AI Grand Prix 決賽；**`2026-12-15`**：DIU Gambit (`PROJ00667`) 截止；**`2026-12-18`**：NIST SP 2400-102 意見徵詢截止；**`2027-01-06`**：DARPA IPTO `AMCOM-DI` / `HYPER-CAP` SBIR 截止。
