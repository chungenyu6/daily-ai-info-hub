# 2026-W51 每週 AI 情報與研究精選週報

- **回顧區間**：`2026-12-14`（週一）至 `2026-12-20`（週日）
- **生成時間**：`2026-12-20T08:25:00-06:00`（America/Chicago）
- **收錄規模**：每日增量情報 **208** 則（6 大類別：`AI Reliability / Eval` 57、`企業與產品` 44、`即將截止提醒` 40、`Cloud / 基礎設施` 31、`UAV / Defense AI` 29、`產業財務` 7）、Research Radar 精選論文 **56** 篇（零重複，每日穩定 8 篇；**Track A 42 篇 / 75.0%**、**Track B 14 篇 / 25.0%**）
- **來源覆蓋趨勢**：週一至週四（`12/14`–`12/17`）依 40 項登錄清單查詢，每日執行率為 **31–32 / 40（77.5%–80.0%）**，期間 `Gmail personal` 因 OAuth 憑證過期標記為 `failed`；週五（`12/18`）起切換至 `SOURCES.yaml` v1.8（38 項登錄來源）並**全面恢復 `Gmail personal` OAuth 授權**（`success_results`，穩定萃取 `Latent Space AINews`、`Marktechpost AI`、`TLDR` 系列、`Ahead of AI`、`Turing Post`、`The Batch` 與《財報狗》等電子報），帶動 `12/18`–`12/20` 查詢率躍升至 **35 / 38（92.1%）**，僅餘 `Shield AI`（Cloudflare 403）、`OpenReview`（`api2` 403 挑戰）與 `Semantic Scholar`（匿名 HTTP 429）標記 `failed`（`Anduril`、`Palantir`、`DoD/CDAO`、`Meta`、`Microsoft` 均依 `AOS.md` §2.1 透過合法 `sitemap.xml` / RSS / `search_web` 交叉驗證補齊）。台灣 4 項國防／無人機來源（`MND/DIO`、`NCSIST`、`亞創中心 Space ChiaYi`、`創未來 Tron Future`）連續 7 日維持 `HTTP 200` 穩定覆蓋。

---

## 一、本週論文來源與 Top Venue 組成統計（56 篇）

| 統計維度 | 分類項目 | 篇數 | 佔比 |
|---|---|---:|---:|
| **來源類型 (`source_origin`)** | `arXiv` | 16 | 28.6% |
| | `Top Venue`（2026 白名單頂會） | 14 | 25.0% |
| | `alphaXiv`（Hot Feed / Curated） | 13 | 23.2% |
| | `Hugging Face`（Daily Papers） | 13 | 23.2% |
| **Top Venue 細分 (`venue_name`)** | `ICML 2026` | 2 | 14.3%（頂會內） |
| | `RSS 2026` | 2 | 14.3% |
| | `IJCAI 2026` | 2 | 14.3% |
| | `CVPR 2026` | 2 | 14.3% |
| | `WACV 2026` | 1 | 7.1% |
| | `ICLR 2026` | 1 | 7.1% |
| | `EMNLP 2026` | 1 | 7.1% |
| | `UAI 2026` | 1 | 7.1% |
| | `NeurIPS 2026` | 1 | 7.1% |
| | `AISTATS 2026` | 1 | 7.1% |

---

## 二、本週三大核心趨勢結論（Meta-Trends）

1. **多代理校準、軌跡保證與監控從「單點分數」邁向「序列與可稽核因果邊界」，同時實證揭露無效潛在通道與雙重監控盲區**
   - 本週多篇頂會與前沿預印本直擊單步校準與隱式監控的系統性失效：`EMNLP 2026` *Per-Step Conformal Calibration Does Not Transfer to Agent Trajectories* 證明單步 CP 在馬可夫複合效應下崩潰（BrowserGym $T=15$ 失覆蓋率飆至 **83.5%**），唯有透過 anytime-valid `TC-WRAPPER` 方能收斂至 **8.9%–9.7%**；`arXiv:2612.27189` 量化微調階段校準資料外洩會令 CP 覆蓋率自 90.0% 驟降至 **44.1%–59.1%**；`arXiv:2612.29341`（*To Fool a Judge, Fool Yourself*）實證 GRPO + LLM 裁判誘發的動機式推理會同時繞過 CoT 與白箱 Oracle Lens 監控；`CRISP` 揭露未檢查因果有效性前綴會高估 CoT 忠實度 **45%**；`Lossless but Meaningless` 則證實免訓練潛在多代理通道多耗 **1.3–2.0× FLOPs** 卻遜於單代理且接收注意力僅 **0.6%–0.8%**。
   - 正向解方沿三條主線成形：(a) **軌跡歸因與線上低延遲預警**（`NeurIPS 2026` *Conformal Agent Error Attribution* 省 64% NFE 並達成 68%–77% 自動回滾修復；`FABLoc` 以 **14.7 ms/step** 達成 74.33% Exact-F1，較 `AgentForesight-7B` 快 70×）；(b) **結構化 UQ 與抑制從眾**（`ICML 2026` *UMAD* 分解 `Sys-EU`/`Sys-AU`、`AISTATS 2026` 單純量 Token 溫度校準語意熵、`IJCAI 2026` *ACSE* AUROC 0.88–0.89、`UAI 2026` *MC-MAS* 壓縮答案熵至 0.026、`More Agents, More Echo` 8-byte 指紋於 17 代理達 >91% 並省 9× token、`ReValue` LMSR 預測市場阻斷從眾、`MetaGrail` 將 AgentDojo ASR 壓至 **2.01%** 與 `LOKI` 局部核解析圖拓撲安全）；(c) **產業端「零生成 Token 決策層」與「形式化邊界隔離」**（Gemini Decision 2、NVIDIA 8B Nemotron 3.5 Decision、Microsoft `.NET IDecisionClient`、Meta `LHL`/`proofcert`、Anthropic `Rattle`、Google Cloud Gemini+Z3 與 AWS Greenlight）。

2. **GNSS-Denied UAV 與反無人機（C-UAS）突破「無成對實飛／熱影像／雜訊對應」瓶頸，與美台實彈自主協同及百億非紅標案同步共振**
   - 學術研究在無 GNSS、極限感測與實飛閉迴路取得密集進展：`ICLR 2026` **AutoFly** 以偽深度編碼＋視覺-LLM 重疊並行推論維持 **15 FPS**（85 ms），完成 200 次實機飛行（戶外樹林 55% SR、Sim-to-Real 落差僅 5 pp）；`IJCAI 2026` **SCOPE** 結合動力學預覽與嚴格 CBF 分層強制，將多機反制圍捕靜態成功率拉升至 **83.10%**、安全成本降 **71.9%**；`CVPR 2026` **PAUL** 與 `WACV 2026` **CAEVL** 分別突破 30%–60% GPS 漂移雜訊對應（58.70% / 52.61% R@1）與免成對 UAV 實飛訓練（1.42 GFLOPs）；`RSS 2026` **When to Act, Ask, or Learn** 與 **Optimal UGV–UAV Partitioning** 分別給出序列 CP 釐清／干預門檻與異質空地協同最壞情況競爭比。前沿預印本進一步補強熱像 ±180° 抗失鎖（`RotSTHN`）、Crazyflie $SE(3)$ 2–4 cm 協同定位、0.37%–0.64% 封包遺失反轉機載/地面卸載閾值（`arXiv:2612.29190`）、`AntiUAV3D`（75.4 萬幀單目 3D 基準）及 Jetson Orin NX LWIR `<6 px`／高速失鎖邊界。
   - 美台防務實務同步進入實彈與採購高峰：美國 F-15EX 於 Emerald Flag 首度指揮搭載 Shield AI Hivemind 之 Anduril **YFQ-44A** 實彈擊落靶機；**Lockheed Martin** 連獲 $90M 陸軍 NGC2 與 $135M 關島 GDS BMS 合約；**DIU** 擴增 Hermeus HyCAT 至 $11.5 億（整合 Anduril 自主軟體）；**DoD** Project Agincourt 揭露 $117.2 億「Elite 8」自主與反無人機計畫；**ARL** 發表微米級 ECRAM 戰術邊緣晶片。台灣則於本週匯聚逾千億級海空無人載具公開招標／閱覽：軍備局 **321.94 億元**（2,299 套、含 710 套濱海 ISR 並強制 ISO 27001 與非紅供應鏈）、海軍 **359.73 億元**遠鴞垂直起降無人機、海軍「小型自殺式無人艇」（296.6 億／1,320 艘規劃）及陸戰隊 **19.86 億元** USV（台船 × HavocAI「鎧戈」備戰），立法院亦二輪保留通過 116 年度逾 5 億元 DIO 斷訊 AI 自主攻擊與反無人機預算。

3. **Agentic RL、遞迴自我改進（RSI）評測與推論基建邁向「巢狀隔離去偽」與「邊緣兆級／全雙工低延遲工程」**
   - 在能力自我演化領域，評測方法學迎來嚴格去偽：**Recurva**（`Harness²`）證實巢狀隔離可見校準與密封留出評估後，於確定性回饋之 CyberGym L1 實現 **1.51×** 修復提升（28.47%→42.87%），但於飽和基準未達顯著，揭露偽遞迴風險；**RSI-Compass** 實證結構化程式碼搜尋在跨場域出現負遷移，而純文字經驗蒸餾達成 5/5 正遷移；**ArtRL**（Meta）、**Training at the Capability Frontier**（Cirrus-Search-35B 95.5%）、**VEL**（p@1→p@3 相對提升 49.3%）與 **NavRSI**（多目標 Pareto Hook 演進）則驗證動態任務合成與經驗學習的邊界。具身世界模型方面，**AuxGeoWAM**（HF #1、純訓練期 3D 幾何去噪零推論延遲、LIBERO 99.25%）、**Narcissus**（NVIDIA Real-to-Sim 僅 5 條規則零急停跨場域遷移）、**DriveRSI**（NAVSIM 92.1 PDMS）與 **DangerWorld**（減少近 80% 危險事件）突破長尾安全模擬，而 **ARC-AGI-3D**（人類 88.1% vs. 最強代理 45.8%）與 **AutoCV-Bench**（規劃-實作解耦降本 59%）精準刻畫自主工程落差。
   - 推論與系統基建呈現指數級降本與多模態實時化：**ESPA** 於 24 GB 筆電與 12 GB 手機本地運行 748B–1.6T MoE（TTFT 壓縮 16.9×）；**OpenAI × Etched** 28 小時自動寫出 97% roofline 核心；**NVIDIA** Vera Rubin 刷新 MLPerf 2× 效能並推 Dynamo 1.8.0（+20% 吞吐）；**Google Cloud** GKE 28 秒啟動百萬 RL 沙盒、SpannerCG MCP 省 50% Token；**SemiAnalysis** 實測 GB300 NVL72 啟用 FP4 Dynamo SGLang 反超 TPU7x 2.2×；OpenAI GPT-Live-1.2、Google Gemini Live Duplex 1、Meta Muse Realtime Voice 與 Inworld STT-1.5（58 ms）全面推進全雙工互動，對應《財報狗》揭露之美光 FY27 Q1 營收暴增 366.3% 至 636.1 億美元（2027 HBM 售罄）與緯創在台千億資本支出。

---

## 三、本週 Top 5 精讀論文（Multi-Signal Ranking）

| 排名 | 論文標題 & 連結 | 來源 / 領域 | 核心突破與入選理由 |
|---:|---|---|---|
| **1** | [Per-Step Conformal Calibration Does Not Transfer to Agent Trajectories](https://aclanthology.org/2026.emnlp-main.1808/) | `EMNLP 2026` · UQ / Agent Safety | **Track A 理論與基準證偽**：證明單步 CP 在馬可夫鏈下之複合失覆蓋定理，於 5 項基準實測 BrowserGym 失覆蓋率飆至 **83.5%**；所提 anytime-valid `TC-WRAPPER` 全數收斂至 **8.9%–9.7%**（平均 9.3%），認證前綴達 **93.8%**。 |
| **2** | [AutoFly: Vision-Language-Action Model for UAV Autonomous Navigation in the Wild](https://iclr.cc/virtual/2026/poster/10011229) | `ICLR 2026` · UAV / Edge AI 實飛 | **Track A 機載 VLA 實飛**：以偽深度編碼與視覺-LLM 管線重疊將單幀推論降至 **85 ms（~15 FPS）**，AirSim 動態障礙成功率領先 OpenVLA **+9.9 pp**，並於 **200 次實機飛行**中在戶外樹林達 **55% SR**（Sim-to-Real 落差僅 5 pp）。 |
| **3** | [SCOPE: Safety-Constrained Online Preview Enforcement for Efficient Encirclement in Multi-UAV Pursuit–Evasion](https://ijcai.org/proceedings/2026/7) | `IJCAI 2026` · Counter-UAS / 安全控制 | **Track A 多機反制圍捕**：結合線上動力學預覽與嚴格 CBF 分層安全強制（HSE），將連續空間多無人機靜態圍捕成功率由次佳 47.10% 推升至 **83.10%**、安全成本大降 **71.9%**（動態成本降 **65.6%**）且已開源。 |
| **4** | [Conformal Agent Error Attribution](https://neurips.cc/virtual/2026/poster/150722) | `NeurIPS 2026` · 錯誤歸因 / 自動回滾 | **Track A 序列錯誤歸因**：提出 filtration-based 序列 Conformal 歸因（LF/RF/TWF）與自動回滾機制，於 Who&When 及多代理基準嚴格滿足 **80%** 覆蓋保證，削減 **64%** 函數評估次數並達成 **68%–77%** 自動修復成功率。 |
| **5** | [PAUL: Uncertainty-Guided Partition and Augmentation for Robust Cross-View Geo-Localization under Noisy Correspondence](https://openaccess.thecvf.com/content/CVPR2026/html/Li_PAUL_Uncertainty-Guided_Partition_and_Augmentation_for_Robust_Cross-View_Geo-Localization_under_CVPR_2026_paper.html) | `CVPR 2026` · UAV / GNSS-Denied | **Track A 抗雜訊定位**：結合雙成分 GMM Co-partition 與證據深度學習（EDL）顯著性遮罩解決 GPS 漂移造成的雜訊對應，於 GTA-UAV 30% 與 60% 雜訊達 **58.70% / 52.61% R@1**，並於實飛 UAV-VisLoc 驗證強健性。 |

---

## 四、本週 2026 Top Venue 正式論文全盤點（共 14 篇）

- **ICML 2026（2 篇）**：
  - [InfoGeo: Information-Theoretic Object-Centric Learning for Cross-View Generalizable UAV Geo-Localization](https://proceedings.mlr.press/v306/zhang26gg.html)（資訊瓶頸跨視角 UAV 地理定位，University→SUES 95.07% R@1、Fog-Snow +7.62%）
  - [Epistemic Gain, Aleatoric Cost: Uncertainty Decomposition in Multi-Agent Debate for Math Reasoning](https://proceedings.mlr.press/v306/qiao26a.html)（Jensen-Shannon `Sys-EU`/`Sys-AU` 分解與 UMAD，弱代理 T=5 準確率 54.8%→66.5%）
- **RSS 2026（2 篇）**：
  - [When to Act, Ask, or Learn: Uncertainty-Aware Policy Steering](https://roboticsproceedings.org/rss22/p142.html)（Diffusion + Dreamer-v3 + 序列 CP 覆蓋 ≥85%，實機干預率壓至 0.05–0.06）
  - [Optimal UGV–UAV Cooperative Partitioning and Inspection of Shortest Paths](https://roboticsproceedings.org/rss22/p042.html)（異質空地協同 $O(m^2)$ 最佳分割，大圖縮減 14.30%–17.97% UGV 通行時間）
- **IJCAI 2026（2 篇）**：
  - [LLMs Uncertainty Quantification via Adaptive Conformal Semantic Entropy](https://ijcai.org/proceedings/2026/711)（免訓練 ACSE 語意熵校準，TriviaQA AUROC 0.88–0.89、FPR@95 降 35.4%）
  - [SCOPE: Safety-Constrained Online Preview Enforcement for Efficient Encirclement in Multi-UAV Pursuit–Evasion](https://ijcai.org/proceedings/2026/7)（動力學預覽＋Strict CBF 多機反制圍捕 83.10% 成功率）
- **CVPR 2026（2 篇）**：
  - [PAUL: Uncertainty-Guided Partition and Augmentation for Robust Cross-View Geo-Localization under Noisy Correspondence](https://openaccess.thecvf.com/content/CVPR2026/html/Li_PAUL_Uncertainty-Guided_Partition_and_Augmentation_for_Robust_Cross-View_Geo-Localization_under_CVPR_2026_paper.html)（EDL + GMM Co-partition 抗 30%–60% 雜訊對應跨視角定位）
  - [Cross-Modal Attention Calibration for LVLM Hallucination Mitigation](https://openaccess.thecvf.com/content/CVPR2026/html/Li_Cross-Modal_Attention_Calibration_for_LVLM_Hallucination_Mitigation_CVPR_2026_paper.html)（免訓練 CMAC 跨模態注意力校準，MS-COCO CHAIRi 降 9.6%）
- **WACV 2026（1 篇）**：
  - [Beyond Paired Data: Self-Supervised UAV Geo-Localization from Reference Imagery Alone](https://openaccess.thecvf.com/content/WACV2026/html/Amadei_Beyond_Paired_Data_Self-Supervised_UAV_Geo-Localization_from_Reference_Imagery_Alone_WACV_2026_paper.html)（CAEVL 免成對實飛資料僅 1.42 GFLOPs，ViLD 100 m 49.68% R@1）
- **ICLR 2026（1 篇）**：
  - [AutoFly: Vision-Language-Action Model for UAV Autonomous Navigation in the Wild](https://iclr.cc/virtual/2026/poster/10011229)（15 FPS 偽深度 UAV-VLA，200 次實飛戶外樹林 55% SR）
- **EMNLP 2026（1 篇）**：
  - [Per-Step Conformal Calibration Does Not Transfer to Agent Trajectories](https://aclanthology.org/2026.emnlp-main.1808/)（證偽單步 CP 並提出 anytime-valid `TC-WRAPPER`）
- **UAI 2026（1 篇）**：
  - [Metacognitive Arbitration as Uncertainty Compression in Multi-Agent Language Models](https://proceedings.mlr.press/v337/rahman26a.html)（`MC-MAS` 後設認知仲裁壓縮答案熵至 0.026 並減少過度自信錯誤）
- **NeurIPS 2026（1 篇）**：
  - [Conformal Agent Error Attribution](https://neurips.cc/virtual/2026/poster/150722)（序列軌跡 Conformal 歸因與自動回滾修復，省 64% NFE）
- **AISTATS 2026（1 篇）**：
  - [Improving Semantic Uncertainty Quantification in Language Model Question-Answering via Token-Level Temperature Scaling](https://proceedings.mlr.press/v300/lamb26a.html)（全域單純量 Token 溫度校準語意熵，SQuAD AUROC 0.666→0.780）

---

## 五、跨來源高熱度 Preprint 亮點（HF Daily Papers / alphaXiv / Open Source）

- **Track A 高價值 Preprint**：
  - **UAV / GNSS-Denied / 反無人機 / 邊緣實飛**：[Rotation-Aware UAV Thermal (`arXiv:2612.23820`)](https://arxiv.org/abs/2612.23820)（±180° 航向誤差不失鎖、誤差降 51%–93%）；[Drift-Aware $SE(3)$ MAV Swarms (`arXiv:2612.21203`)](https://arxiv.org/abs/2612.21203)（3 架 Crazyflie 2–4 cm 精度）；[TokenGeo (`alphaXiv:2612.25006`)](https://www.alphaxiv.org/abs/2612.25006)（免訓練跨場域 98.57% R@1）；[ViewFly (`arXiv:2612.17877`)](https://arxiv.org/abs/2612.17877) 與 [ActUAV (`arXiv:2612.22279`)](https://arxiv.org/abs/2612.22279)（UAV-VLN 實飛驗證與碰撞率 2.50%）；[When Should Drones Detect Objects Onboard? (`arXiv:2612.29190`)](https://arxiv.org/abs/2612.29190)（量化 0.37%–0.64% 遺失率反轉機載/地面卸載閾值）；[AntiUAV3D (`arXiv:2612.18553`)](https://arxiv.org/abs/2612.18553)（75.4 萬幀單目 3D 反無人機）；[LWIR Tracking Evaluation (`arXiv:2612.27072`)](https://arxiv.org/abs/2612.27072)（Jetson Orin NX `<6 px` 崩潰邊界）；[Safety Handshakes (`arXiv:2612.27056`)](https://arxiv.org/abs/2612.27056)（10,048 模擬＋77 次實機驗證跨層契約）；[Stereo Visual Navigation (`alphaXiv:2612.25559`)](https://www.alphaxiv.org/abs/2612.25559)（純 CPU 4.6 Hz 抗欺騙）；[HierGeo (`arXiv:2612.29418`)](https://arxiv.org/abs/2612.29418)；[Free-Flight MARL (`alphaXiv:2612.26895`)](https://www.alphaxiv.org/abs/2612.26895)。
  - **UQ / 校準 / 多代理共識**：[FABLoc (`arXiv:2612.17924`)](https://arxiv.org/abs/2612.17924)（14.7 ms/step 線上錯誤歸因、快 70×）；[More Agents, More Echo (`HF:2612.24280`)](https://huggingface.co/papers/2612.24280)（8-byte 指紋於 17 代理達 >91%）；[QuorumGuard (`arXiv:2612.21296`)](https://arxiv.org/abs/2612.21296)（非同步共識 +44.0 pp、P95 降 3.14×）；[PMI-OE (`alphaXiv:2612.17799`)](https://www.alphaxiv.org/abs/2612.17799)（ARL 合作軌跡終局 UQ）；[U-tagging (`alphaXiv:2612.20219`)](https://www.alphaxiv.org/abs/2612.20219)（陳述級信念標記）；[Bayesian-RUA (`alphaXiv:2612.22791`)](https://www.alphaxiv.org/abs/2612.22791)（後驗認知控制 +33.3 pp）；[Conformal VPR (`alphaXiv:2612.26890`)](https://www.alphaxiv.org/abs/2612.26890)；[CP Data Leakage (`arXiv:2612.27189`)](https://arxiv.org/abs/2612.27189)；[ReValue (`alphaXiv:2612.26870`)](https://www.alphaxiv.org/abs/2612.26870)（LMSR 市場抗從眾）；[FRAME (`arXiv:2612.22655`)](https://arxiv.org/abs/2612.22655)（邊緣多機實測）。
  - **證偽 / 安全 / 失敗偵測**：[MetaGrail (`alphaXiv:2612.28644`)](https://www.alphaxiv.org/abs/2612.28644)（AgentDojo ASR 2.01%）；[To Fool a Judge (`arXiv:2612.29341`)](https://arxiv.org/abs/2612.29341)（CoT 與白箱監控雙盲區）；[Lossless but Meaningless (`arXiv:2612.28783`)](https://arxiv.org/abs/2612.28783)（潛在通道診斷證偽）；[LOKI (`alphaXiv:2612.28226`)](https://www.alphaxiv.org/abs/2612.28226)（局部核免模擬評估辯論圖安全性）；[Embodied-SafeWorld (`HF:2612.21936`)](https://huggingface.co/papers/2612.21936)（7/8 世界模型危險拒絕率 0%）；[CRISP (`arXiv:2612.29399`)](https://arxiv.org/abs/2612.29399)（CoT 干預因果有效性準則）。
- **Track B 前沿趨勢焦點**：
  - **RSI 評測與 Agentic RL**：[Recurva (`HF 42 upvotes`, `2612.29132`)](https://huggingface.co/papers/2612.29132)（巢狀隔離 Harness²，CyberGym L1 1.51×）；[RSI-Compass (`HF`, `2612.18769`)](https://huggingface.co/papers/2612.18769)（Tier 0–2 揭示程式碼搜尋負遷移）；[ArtRL (`HF`, `2612.21970`)](https://huggingface.co/papers/2612.21970)（Meta 線上自適應任務重寫）；[NavRSI (`HF`, `2612.25663`)](https://huggingface.co/papers/2612.25663)（多目標 Pareto Hook 演進）；[VEL (`alphaXiv`, `2612.18128`)](https://www.alphaxiv.org/abs/2612.18128)；[Capability Frontier Task Synthesis (`HF`, `2612.28290`)](https://huggingface.co/papers/2612.28290)（Cirrus-Search-35B 95.5%）；[Thanks for Failing (`HF`, `2612.21487`)](https://huggingface.co/papers/2612.21487)（Meta/UCB FLEx 失敗對比搜尋）。
  - **具身世界模型與邊緣兆級架構**：[AuxGeoWAM (`HF #1 · 42 upvotes`, `2612.21728`)](https://huggingface.co/papers/2612.21728)（純訓練期 3D 幾何監督零推論延遲）；[ESPA (`HF 56 upvotes`, `2612.29160`)](https://huggingface.co/papers/2612.29160)（12 GB 手機／24 GB 筆電本地運行 748B–1.6T MoE）；[Narcissus (`alphaXiv`, `2612.26114`)](https://www.alphaxiv.org/abs/2612.26114)（NVIDIA Real-to-Sim 5 條規則零急停遷移）；[DriveRSI (`alphaXiv`, `2612.22613`)](https://www.alphaxiv.org/abs/2612.22613)；[DangerWorld (`HF`, `2612.29367`)](https://huggingface.co/papers/2612.29367)；[ARC-AGI-3D (`HF 79 upvotes`, `2612.28817`)](https://huggingface.co/papers/2612.28817)；[AutoCV-Bench (`HF 43 upvotes`, `2612.29408`)](https://huggingface.co/papers/2612.29408)。

---

## 六、產業界、美台防務自主與財報關鍵訊號

1. **美台防務自主與百億無人載具採購高峰**
   - **美軍實彈協同與平台採購**：F-15EX 於 Emerald Flag 指揮搭載 Shield AI Hivemind 之 Anduril **YFQ-44A** 實彈發射 AIM-120 擊落靶機；**Lockheed Martin** 獲美陸軍 **$90M NGC2** 正式部署管理商及 **$135M 關島 GDS BMS** 合約；**DIU** 擴增 Hermeus HyCAT 合約 $9.21 億至 **$11.5 億美元**（整合 Anduril 自主軟體）；**DoD** Project Agincourt 揭露 $117.2 億「Elite 8」計畫與 AUTOWARCOM 藍圖，Drone Dominance「Gauntlet 2.5」選出 4 家轟炸無人機優勝廠；美陸軍啟用 Saronic 180 呎「Marauder」MUSV 90 天補給實測並授 Carnegie Robotics $6.057 億自主後勤車合約；**AeroVironment** P550 通過 MOSA 驗證；**Anduril** 與 AEye 簽署 5 年期 Apollo LiDAR 合約；**AFRL** 完成 XQ-67A BLOS 飛試；**ARL** 發表微米級 ECRAM 戰術晶片；**Palantir** 擴大 Zeta Global 第一方即時資料串接 Foundry 合作；美國參議院臨時撥款案納入 $20 億 DoD AI/資安經費。
   - **台灣百億標案與立院預算**：軍備局啟動 **321.9381 億元**「沉浸式無人機等 5 項」公開招標（2,299 套、含 710 套濱海監偵型 ISR，強制飛控資安、ISO/IEC 27001 與全機非紅供應鏈）；海軍 **359.73 億元**「遠鴞」垂直起降無人機（280 架＋140 套導控）；海軍「小型自殺式無人艇」（296.6 億／1,320 艘規劃）意見徵詢；海軍陸戰隊 **19.86 億元** USV 公開閱覽（台船 × HavocAI 12/18 發表「鎧戈 KaiKoa」備戰）；立法院外交國防委員會二輪審查保留通過 116 年度逾 **5 億元** DIO 電戰斷訊 AI 自主攻擊與反無人機預算。

2. **前沿全雙工模型、零生成 Token 決策與硬體級安全隔離**
   - **模型與工作流**：**OpenAI** 發表全雙工視聽 `GPT-Live-1.2` 與即時電腦操作介面 `Skydive`（提速 >10×）；**Google DeepMind** 推出 `Gemini Live Duplex 1`、`Gemini Helium`（AA v5.1 追平 Opus 5.5 且成本降逾 6 成）與離線生醫 `EmbeddingGemma`；**Meta** 發表 30B Apache 2.0 離線代理 `Muse Glimmer 1.5`、`Muse Realtime Voice` 與 `Muse Image/Video 2`；**Anthropic** 上線 MCP Skills GA、Claude Code 自託管 Agent Proxy Beta、OpenTelemetry GA 與 1 億美元「Claude Conjectures」計畫；**Google Cloud** 於 `Google Antigravity` 推出 `/swarm` 與 `Gemini Orchestrator`（省 24% 配額、提速 19%）；**Perplexity** 開源 321B `Hydra 1 Flash`；**Inworld AI** 發表 58 ms `STT-1.5`。
   - **安全、形式驗證與治理**：Google DeepMind 推出前沿網防 `Gemini Titanium`；「零生成 Token 決策」成為高頻護欄新標準（`Gemini Decision 2`、`NVIDIA 8B Nemotron 3.5 Decision` ECE `<0.55%`、`.NET IDecisionClient`）；形式化驗證（Meta `LHL`/`proofcert`、Anthropic `Rattle`、Google Cloud Gemini+Z3）與企業隔離機制（AWS `Greenlight` / `AgentCore Policy` / PQC 2027-03 遷移、Microsoft 三重權杖委派、Google Cloud 零延遲即時評判與 NIST COSIS / 深偽鑑識 RFI）全面推進，同時 Azure 公布跨區事故 `YG6T-SK8`（`RDAgent` 記憶體缺陷）初步 PIR。

3. **算力基建壓縮、連接器復原與台美供應鏈財經訊號**
   - **推論效率躍進**：**OpenAI × Etched** 28 小時寫出 97% roofline 核心；**NVIDIA** Vera Rubin 刷新 MLPerf 2× 效能、Dynamo 1.8.0（+20% 吞吐）與 `cuopt-mip-algorithm-discovery`；**Google Cloud** GKE 28 秒啟動百萬 RL 沙盒、SpannerCG MCP（省 50% Token）、Snap H100 RL 提速 2.68×；**SemiAnalysis** 實測 GB300 NVL72 啟用 FP4 Dynamo SGLang 反超 TPU7x 2.2×。
   - **資本與台廠供應鏈（12/18 Gmail 復原後完整補齊）**：**Databricks** 完成 40 億美元融資（估值 2,360 億美元）；**OpenAI** 2027 企業報告顯示代理產品輸出 Token 佔比由 38% 翻倍至 76%；**美光（MU）** FY27 Q1 營收年增 366.3% 至 **636.1 億美元**（毛利率 87%、2027 HBM 全數售罄並與 Wolfspeed 簽 6 億美元合約）；**緯創（3231）** 今明兩年在台維持千億級資本支出；**耐特（8058）** 掛牌搶攻 AI BBU 與無人機複材；**鴻海** 砸 6 億歐元赴波蘭建 EV 軟體廠；**威剛** 入股 **撼訊** 4.92%。

---

## 七、下週即時截止提醒（2026-12-21 起）

- **`2026-12-21`（週一，剩 1 天）**：[台灣海軍陸戰隊 19.86 億元「水面無人載具（USV）」公開閱覽（案號 `PC16010L`）](https://def.ltn.com.tw/article/breakingnews/5673446) — 含無人艇載具、導控模組、機動指管車及中繼台等 5 項，嚴守非紅供應鏈。
- **`2026-12-23` 09:00（週三，剩 3 天）**：[台灣海軍 359.73 億元「智慧垂直起降型無人機」遠鴞專案（案號 `PA16355L136`）](https://acebidx.com/zh-TW/docs/tender/id/c67824e0-b4f4-403d-8692-38196db0c5e4) — 280 架具 SAR/ISAR 與 EO/IR 複合酬載 VTOL 無人機及 140 套導控系統投標截止（同日 11:00 開標）。
- **`2026-12-23` 10:00（週三，剩 3 天）**：[國防部軍備局 321.94 億元「沉浸式無人機等 5 項」第 202 廠徵商說明會](https://def.ltn.com.tw/article/breakingnews/5672996) — 涵蓋 2,299 套（含 710 套濱海監偵型 ISR），預計 `2027-01-15` 開標。
- **`2026-12-23`（週三，剩 3 天）**：[`DARPA-SN-27-19`「Photonic Computing in Transit」光子深度神經網路運算 RFI](https://sam.gov/opp/1036ecd78a424405b4a53e53363cfe53/view) — Multi X Office 徵求支援高密度 DNN 拓撲之傳輸中光子運算與光學權重儲存構想。
- **`2026-12-24` 23:59:59 EST（週四，剩 4 天）**：[`DIU` Bridge Program `PROJ00728 (CLASS ACT / HQ084526SC002)` 與 `PROJ00729` 海域反無人系統雙徵案](https://www.diu.mil/work-with-us/submit-solution/PROJ00728) — 徵求水下、水面與空中無人系統長距偵測追蹤與測試評估方案。
- **`2026-12-25` 前（週五，剩 5 天）**：[台灣海軍「小型自殺式無人艇」（296.6 億／1,320 艘規劃）公開閱覽意見徵詢](https://www.rti.org.tw/news?uid=3&pid=1058394) — 40 節以上、250 浬航程無人艇公開閱覽回饋，預計 2027 年 1 月啟動招標。
- **`2026-12-27`（週日，剩 7 天）**：[`DARPA-SN-27-16`「DARPA Lift Challenge 2」無人重載垂起飛行競賽特別公告](https://sam.gov/workspace/contract/opp/83b9f9f9891f40229c3a879983bf9d2d/view) — TTO 針對無跑道自主重載無人飛行系統競賽之特別公告截止。
