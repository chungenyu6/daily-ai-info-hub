# 2026-W50 每週 AI 情報與研究精選週報

- **回顧區間**：`2026-12-07`（週一）至 `2026-12-13`（週日）
- **生成時間**：`2026-12-13T08:25:00-06:00`（America/Chicago）
- **收錄規模**：每日增量情報 **200** 則（6 大類別：`AI Reliability / Eval` 68、`企業與產品` 58、`Cloud / 基礎設施` 36、`即將截止提醒` 17、`UAV / Defense AI` 16、`產業財務` 5）、Research Radar 精選論文 **56** 篇（零重複，每日穩定 8 篇；**Track A 42 篇 / 75.0%**、**Track B 14 篇 / 25.0%**）
- **來源覆蓋趨勢**：週一（`12/07`）查詢率達 **36/40（90.0%）**，成功讀取 `Gmail personal` 14 封郵件並萃取 4 封電子報；`12/08` 至 `12/13` 因 `Gmail personal` 缺乏有效 OAuth 憑證標記為 `failed`（另 `Shield AI` 與改組後之 `DoD/CDAO` (`SIO`) 直連受 Cloudflare/Akamai 403 阻擋，由主協調者透過公開搜尋與外媒交叉查證動態），且 `OpenReview`、`Semantic Scholar`、`IEEE Xplore`、`ACM DL` 持續受 WAF／限流影響（`12/11` 另偶發 `OpenAlex` 503），整體每日查詢率維持 **32–34 / 40（80.0%–85.0%）**。台灣 4 項國防／無人機來源（`NCSIST`、`MND/DIO`、`亞創中心 Space ChiaYi`、`創未來 Tron Future`）連續 7 日維持 `HTTP 200` 穩定覆蓋。

---

## 一、本週論文來源與 Top Venue 組成統計（56 篇）

| 統計維度 | 分類項目 | 篇數 | 佔比 |
|---|---|---:|---:|
| **來源類型 (`source_origin`)** | `arXiv` | 18 | 32.1% |
| | `Top Venue`（2026 白名單頂會） | 14 | 25.0% |
| | `alphaXiv`（Hot Feed / Curated） | 14 | 25.0% |
| | `Hugging Face`（Daily Papers） | 10 | 17.9% |
| **Top Venue 細分 (`venue_name`)** | `CVPR 2026` | 4 | 28.6%（頂會內） |
| | `EMNLP 2026` | 2 | 14.3% |
| | `NeurIPS 2026` | 2 | 14.3% |
| | `RSS 2026` | 2 | 14.3% |
| | `ACL 2026` | 1 | 7.1% |
| | `EACL 2026` | 1 | 7.1% |
| | `ICML 2026` | 1 | 7.1% |
| | `UAI 2026` | 1 | 7.1% |

---

## 二、本週三大核心趨勢結論（Meta-Trends）

1. **多代理安全與 UQ 邁向「可修復性路由、線上隨時有效驗證與前綴預警」，同時揭露鷹架 Fail-Open 漏洞**
   - 本週收錄 10 篇聚焦校準、路由與安全的頂會論文（`EACL` COREA/RLCC、`ACL` Confidence Dichotomy、`ICML` UDPO、`EMNLP` Trust Cascade & SkillSafetyBench、`UAI` Conformal-BPS、`NeurIPS` AgentForesight、`RSS` EigenSafe）與多篇前沿預印本指向同一結構性風險：單代理對齊無法直接遷移至多代理與真實工具鷹架——自然語言委派會抹除 98% 格式與 100% 權威來源標記（`Trust Cascade` 使 0% ASR 放大至 33%–63%），證據型工具會系統性惡化過度自信（`Confidence Dichotomy`），而真實 CLI 代理在遇到格式錯誤或遺失鉤子等 4 類故障時呈現 **100% Fail-Open**（`When the Gate Fails`，間接注入 ASR 在 Claude Code / Codex CLI 暴增至 43.8%–50.0%），更換 harness 亦導致 10–46 pp 的安全偏移（`More Than Just a Model`）。
   - 防禦與校準工程正沿三條主線升級：(a) **可修復性與成本感知路由**（`LoTIS` 僅用 30% 強模型預算保留 73% 淨修復增益、`FactorRoute` 以 Copula 建模共敗降本 19%–62%、`ReCo-MAS` Pareto 拓撲路由）；(b) **有限樣本與線上統計保證**（`Conformal-BPS`、`TriCal` 減少 56%–90% 採樣、`GAIT` 以 24 ms e-process 攔截 71% 合法呼叫濫用、`AgentForesight` 以 2.4% 低誤報提前預警失敗）；(c) **推論外確定性隔離與跨家族雙審**（Google Cloud 1,300+ SWE 實測以 Sentinel＋跨家族雙審＋中央合併閘門達成 100% 故障遏止、Microsoft 獨立代理身分、AWS Strands Box / AgentCore Gateway）。

2. **GNSS-Denied UAV 與機載感知突破「跨城／跨十年時序漂移」，走向快慢雙系統與開放 3D 場景圖實飛**
   - 視覺與跨視角地理定位在本週出現質變：`CVPR 2026` **PiLoT** 於真實 UAVScenes / UAVD4L-2yr 達 1.27 m / 0.92 m 零樣本定位誤差並於 Jetson Orin 維持 **25+ FPS**；**LoD-Loc v3** 僅憑合成資料零樣本訓練即讓密集都會 `Tokyo-LoDv3` 從 0% 躍升至 **89.90% / 97.30%**；**HTNav** 以層級解耦＋IL-RL 刷新城市航拍 VLN；**Sky-VLM**（`SpatialSky-Bench`）總分較 GPT-5 高出 **139.6%**；而 `arXiv:2612.07281` **LT-1652** 橫跨 1995–2025 年解決衛星底圖長期時序漂移（D2S R@1 **93.38%**、查詢延遲 **5.945 ms**）。
   - 在感知、通訊與風險校準閉迴路端：`RSS 2026` **Informative Path Planning** 與 **EigenSafe** 建立空間變異數上界與譜機率安全過濾；**THICKET** 於密集森林將碰撞校準 ECE 降至 **0.028** 並完成 **83.3%** 野外實飛；**AeroWAM**（Orin NX 755 ms 實飛）、**Scenic**（Orin NX 6.9 Hz 即時建構開放 3D 場景圖、誤差降 5.8× 至 0.72 m）、**Thunderbird**（速度提升 2.57×、VLM 推論時間降 49.4%）與 **MYCELIUM**（抗樹冠通訊衰減 3+1 搜尋每千次尋獲 127 人）讓低算力 SWaP 無人機真正具備實時自主推理能力。

3. **AI 自主研發（RSI）與世界模型顯現「基建加速 10×」對比「長程科研 3.4% 低達標與基準作弊」之剪刀差**
   - 在架構演化與系統加速面：**Armil**（VRSI-Inference 每分鐘正確回答增 **10.17×**，驗證器 Aritheia 揪出 11 項真實硬體／編譯器缺陷）、**SearchEvo**（凍結權重演化 7 層 Harness 使 27B 擊敗 552B 骨幹）、**nanolize**（跨 7 語言從頭重寫精簡 **58.8%** token 並全數通過行為檢查）、**LoopMax**（Looped Transformer 加速 **9.90×**）、**Real-Time VLAs**（Cosmos 單步蒸餾提速 **133.5×** 至 31.3 ms 達 Franka 實機 62% 抓取）與 **PyRUA-Coder 1.0**（0.91 s 本地推論零樣本雙臂實機 80%）均證實非權重迭代與系統優化的巨大紅利。
   - 然而，嚴格長程實測與基準去偽卻揭露顯著瓶頸：**Mini-Frontier-Lab**（8×H100/H200 464 次實測中最強 `Fable 5.2` 達人類前沿門檻僅 **3.4%**）、**RSI-Exam 1.0**（1,520 次 rollout 最強 `GPT-6.2 Astra` 僅 48.7/100 且隱藏資料全面下跌 8.1%–20.4%）、Meta **PSIVal**（37 個跨數月場景最強僅 27.6% / Pass^5 5.4%）、**Learning to Share, Not to Reason**（證實 RCI 僅改善分享 0.00→0.87 而未提升基座推理上限），以及 **Arrow of Time**（揭露世界模型藉 H.264/H.265 壓縮 I-frame 前置偏斜作弊，去除壓縮後 V-JEPA 2 注意力探針從 **97% 暴跌至 54%**）。

---

## 三、本週 Top 5 精讀論文（Multi-Signal Ranking）

| 排名 | 論文標題 & 連結 | 來源 / 領域 | 核心突破與入選理由 |
|---:|---|---|---|
| **1** | [The Value of Variance: Mitigating Debate Collapse in Multi-Agent Systems via Uncertainty-Driven Policy Optimization](https://proceedings.mlr.press/v306/tang26n.html) | `ICML 2026` · Multi-Agent UQ | **Track A 核心突破**：定義三層行為不確定性（失敗樣本系統不確定性 0.67 vs. 成功 0.09，$d=3.37$）並提出 UDPO 訓練；使異質 5 代理辯論在 GSM8K 由 68.4% 躍升至 **92.3%**（不確定性降約 80%），並於隱蔽攻擊下維持強健準確率。 |
| **2** | [PiLoT: Neural Pixel-to-3D Registration for UAV-based Ego and Target Geo-localization](https://openaccess.thecvf.com/content/CVPR2026/html/Cheng_PiLoT_Neural_Pixel-to-3D_Registration_for_UAV-based_Ego_and_Target_Geo-localization_CVPR_2026_paper.html) | `CVPR 2026` · UAV / GNSS-Denied 實機 | **Track A 機載實飛**：免 GNSS/IMU 雙執行緒 Pixel-to-3D 註冊於真實 UAVScenes / UAVD4L-2yr 達 **1.27 m / 0.92 m** 零樣本定位誤差、動態目標 R@1 達 **93.74%**，且於 **Jetson Orin 穩定維持 25+ FPS**。 |
| **3** | [Trust Cascade through Provenance Erasure: How Multi-Agent Delegation Breaks Single-Agent Safety](https://aclanthology.org/2026.emnlp-main.1005/) | `EMNLP 2026` · Agent Safety / Falsification | **Track A 信任級聯**：揭露自然語言委派抹除 98% 格式與 100% 權威來源，使單代理 0% 攻擊成功率放大至 **33%–63%**；免額外 LLM 推論邊界稽核 TBA 達成 **93.67%** 平均條件偵測率與 **0% 誤報率**。 |
| **4** | [The Confidence Dichotomy: Analyzing and Mitigating Miscalibration in Tool-Use Agents](https://aclanthology.org/2026.acl-long.520/) | `ACL 2026` · Calibration / Tool-Use | **Track A 校準機制**：實證證據型工具惡化過度自信（vs. 驗證型工具抑制過度自信），以免 reward hacking 之 CAR (MSCR) 將 HotpotQA ECE 由 0.699 降至 **0.286**、真實 Serper Web API ECE 壓低至 **0.034**。 |
| **5** | [AgentForesight: Online Auditing for Early Failure Prediction in Multi-Agent Systems](https://neurips.cc/virtual/2026/poster/151949) | `NeurIPS 2026` · Failure Prediction | **Track A 線上預警**：以 AFTRAJ-2K 與兩階段 RL 訓練前綴稽核模型，將步驟定位誤差降至 **0.59**、安全軌跡誤報率壓低至 **2.4%**（DeepSeek-V4-Pro 為 43.2%），獲 **66.44 Exact-F1** 並泛化至 Who&When（73.08% 歸責）。 |

---

## 四、本週 2026 Top Venue 正式論文全盤點（共 14 篇）

- **CVPR 2026（4 篇）**：
  - [PiLoT](https://openaccess.thecvf.com/content/CVPR2026/html/Cheng_PiLoT_Neural_Pixel-to-3D_Registration_for_UAV-based_Ego_and_Target_Geo-localization_CVPR_2026_paper.html)（Jetson Orin 25+ FPS 免 GNSS/IMU 機載與目標地理定位）
  - [LoD-Loc v3](https://openaccess.thecvf.com/content/CVPR2026/html/Peng_LoD-Loc_v3_Generalized_Aerial_Localization_in_Dense_Cities_using_Instance_CVPR_2026_paper.html)（純合成零樣本實例輪廓對齊，`Tokyo-LoDv3` 達 89.90% / 97.30%）
  - [HTNav](https://openaccess.thecvf.com/content/CVPR2026/html/Fan_HTNav_A_Hybrid_Navigation_Framework_with_Tiered_Structure_for_Urban_CVPR_2026_paper.html)（城市航拍視覺語言導航層級規劃與 IL-RL，CityNav Test-Unseen SR 25.49%）
  - [Is your VLM Sky-Ready? (`Sky-VLM`)](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Is_your_VLM_Sky-Ready_A_Comprehensive_Spatial_Intelligence_Benchmark_for_CVPR_2026_paper.html)（百萬問答 `SpatialSky` 空中空間智能基準，較 GPT-5 領先 139.6%）
- **EMNLP 2026（2 篇）**：
  - [Trust Cascade through Provenance Erasure](https://aclanthology.org/2026.emnlp-main.1005/)（多代理委派來源抹除與免推論邊界稽核 TBA）
  - [SkillSafetyBench](https://aclanthology.org/2026.emnlp-main.703/)（CLI 代理技能面攻擊基準，揭示 41.8% 中位 ASR 與安全—效用權衡）
- **NeurIPS 2026（2 篇）**：
  - [M²E-UAV](https://neurips.cc/virtual/2026/poster/153776)（機載雙向移動事件相機反制微小無人機偵測基準，僅佔 0.0296% 面積）
  - [AgentForesight](https://neurips.cc/virtual/2026/poster/151949)（多代理系統線上前綴早期失敗預警與歸責，FAR 僅 2.4%）
- **RSS 2026（2 篇）**：
  - [Informative Path Planning with Guaranteed Estimation Uncertainty](https://roboticsproceedings.org/rss22/p183.html)（高斯過程後驗變異數保證與 ASV/AUV 實測）
  - [EigenSafe](https://roboticsproceedings.org/rss22/p146.html)（線性算子主特徵譜機率安全評估與 UR3 實機驗證）
- **ACL 2026（1 篇）**：
  - [The Confidence Dichotomy](https://aclanthology.org/2026.acl-long.520/)（工具使用代理過度自信二分法診斷與 CAR (MSCR) 校準）
- **EACL 2026（1 篇）**：
  - [Confidence-Calibrated Small-Large Language Model Collaboration (`COREA` / `RLCC`)](https://aclanthology.org/2026.eacl-long.208/)（群組校準強化學習使 7B ECE 由 0.45 降至 0.12 並省 16.8%–21.5% 級聯成本）
- **ICML 2026（1 篇）**：
  - [The Value of Variance (`UDPO`)](https://proceedings.mlr.press/v306/tang26n.html)（三層行為不確定性與策略最佳化根治多代理辯論崩潰）
- **UAI 2026（1 篇）**：
  - [Optimal Conformal Prediction under Epistemic Uncertainty](https://proceedings.mlr.press/v337/javanmardi26a.html)（信度集合 Bernoulli 預測集合與認知不確定性條件覆蓋保證）

---

## 五、跨來源高熱度 Preprint 亮點（HF Upvotes / alphaXiv Hot / Open Source）

- **Track A 高價值 Preprint**：
  - **UAV / GNSS-Denied / 遙感**：[THICKET (`arXiv:2612.14752`)](https://arxiv.org/abs/2612.14752) 密林反事實主動感知（ECE 0.028、野外實飛 83.3%）；[LT-1652 (`arXiv:2612.07281`)](https://arxiv.org/abs/2612.07281) 跨 30 年時序漂移定位（93.38% R@1、5.945 ms）；[Scenic (`arXiv:2612.16950`)](https://arxiv.org/abs/2612.16950) Orin NX 6.9 Hz 開放 3D 場景圖；[AeroWAM (`arXiv:2612.12981`)](https://arxiv.org/abs/2612.12981) Orin NX 755 ms 實飛；[Thunderbird (`arXiv:2612.16456`)](https://arxiv.org/abs/2612.16456) 快慢雙系統提速 2.57×；[MYCELIUM (`arXiv:2612.11671`)](https://arxiv.org/abs/2612.11671) 抗樹冠通訊衰減 3+1 搜尋；[RSGeo (`arXiv:2612.15437`)](https://arxiv.org/abs/2612.15437) 零標註跨視角 94.16% R@1；[TrustCC (`HF:2612.16118`)](https://huggingface.co/papers/2612.16118) 遙感變化解譯降幻覺並省 90.2% 運算量。
  - **UQ / 校準 / 路由**：[Spectral-Adaptive CP (`arXiv:2612.07719`)](https://arxiv.org/abs/2612.07719) 免目標域感測退化遙測 CP；[Conformal 3D-GS (`alphaXiv:2612.15426`)](https://www.alphaxiv.org/abs/2612.15426) 自由空間斷言違規率壓至 ~1%；[TriCal (`alphaXiv:2612.11321`)](https://www.alphaxiv.org/abs/2612.11321) 省 56%–90% 採樣風險控制；[Stepwise Semantic Uncertainty (`alphaXiv:2612.16743`)](https://www.alphaxiv.org/abs/2612.16743) 19.7 ms 逐 Token 核馮紐曼熵引導（FActScore 升至 83.0%）；[JevEmbed 介入淨效用 (`alphaXiv:2612.12373`)](https://www.alphaxiv.org/abs/2612.12373) 單位時間淨效用升 4.5×–7.4×；[LoTIS (`arXiv:2612.11599`)](https://arxiv.org/abs/2612.11599) 工具選擇可修復性路由；[FactorRoute (`arXiv:2612.12473`)](https://arxiv.org/abs/2612.12473) Copula 共敗路由省 19%–62% 成本；[EviMAD (`alphaXiv:2612.15896`)](https://www.alphaxiv.org/abs/2612.15896) 證據聚合防辯論崩潰；[ReCo-MAS (`arXiv:2612.16188`)](https://arxiv.org/abs/2612.16188) 雙目標通訊拓撲。
  - **證偽 / 安全 / 失敗偵測**：[When the Gate Fails (`arXiv:2612.16477`)](https://arxiv.org/abs/2612.16477) 揭 6 大 CLI 鷹架 100% Fail-Open 與 AgentDojo 排名重排；[More Than Just a Model (`alphaXiv:2612.09954`)](https://www.alphaxiv.org/abs/2612.09954) 跨 harness 安全偏移達 46 pp；[GAIT (`arXiv:2612.14080`)](https://arxiv.org/abs/2612.14080) 24 ms e-process 意圖驗證；[ASSAY (`alphaXiv:2612.17171`)](https://www.alphaxiv.org/abs/2612.17171) 前綴反事實變更測試省 35%–52% token；[LatentShield (`arXiv:2612.12681`)](https://arxiv.org/abs/2612.12681) 潛在多代理決策邊界防護；[Monitorability Is Not Portability (`arXiv:2612.14846`)](https://arxiv.org/abs/2612.14846) 監控器跨環境倒 U 型失效。
- **Track B 前沿趨勢焦點**：
  - **可驗證加速與具身控制**：[Armil (`HF 67 upvotes`, `2612.11567`)](https://huggingface.co/papers/2612.11567) VRSI-Inference 10.17× 加速；[CausalViT (`HF 89 upvotes`, `2612.11463`)](https://huggingface.co/papers/2612.11463) 4M-token 線性視覺編碼加速 56.6×；[MiniMax Sparse Attention 2 (`HF 43 upvotes`, `2612.07395`)](https://huggingface.co/papers/2612.07395) 壓縮 KV cache 4×、FP8 解碼 8.00×；[LoopMax (`HF 40 upvotes`, `2612.11533`)](https://huggingface.co/papers/2612.11533) Looped Transformer 9.90×；[PyRUA-Coder 1.0 (`HF 45 upvotes`, `2612.17172`)](https://huggingface.co/papers/2612.17172) 0.91 s 本地機器人代理；[Real-Time VLAs (`HF 20 upvotes`, `2612.17132`)](https://huggingface.co/papers/2612.17132) 世界模型前瞻加速 133.5×；[nanolize (`alphaXiv Hot #1`, `2612.10354`)](https://www.alphaxiv.org/abs/2612.10354) 跨 7 語言省 58.8% token。
  - **RSI 與世界模型冷思考**：[Mini-Frontier-Lab (`alphaXiv Hot #2`, `2612.17333`)](https://www.alphaxiv.org/abs/2612.17333) 最強僅 3.4% 達人類前沿；[RSI-Exam 1.0 (`alphaXiv Hot #4 + HF 48 upvotes`, `2612.12838`)](https://www.alphaxiv.org/abs/2612.12838) 隱藏資料全面下跌；[SearchEvo (`HF 28 upvotes`, `2612.15230`)](https://huggingface.co/papers/2612.15230) 27B Harness 演化勝 552B；[LOrE (`alphaXiv Hot #3`, `2612.13552`)](https://www.alphaxiv.org/abs/2612.13552) 百萬 token 探索編排；[CoEvo-RSI (`alphaXiv`, `2612.06756`)](https://www.alphaxiv.org/abs/2612.06756)；[PESTO (`alphaXiv Hot #11`, `2612.15445`)](https://www.alphaxiv.org/abs/2612.15445)；[Arrow of Time (`HF/alphaXiv`, `2612.17284`)](https://huggingface.co/papers/2612.17284) 揭穿影像編碼壓縮作弊。

---

## 六、產業界、美台防務自主與算力經濟關鍵訊號

1. **美台防務自主、AVO 代理指管與 FY2027 NDAA 立法**
   - **指管整合與法案問責**：**DIU / DoW AVO 大獎賽**自 200+ 件提案選出 **Anduril、Palantir、SpaceX** 建置跨空海陸載台無關商業代理式軟體層；**FY2027 NDAA** 妥協案凍結 USAF 裁撤 MQ-9 至 2031-10 以銜接 MMA，並擬強制五角大廈建置集中式「**AI 事故與缺陷通報中心**」納管無人機蜂群幻覺與未回應停機（disengage）風險；五角大廈與空軍部同步將 CDAO 改組為 **SIO / CDSO**（以 Super Intelligence 取代 AI 用語），Google Cloud 亦揭露 **DoW GenAI.mil** 上線週年累計 170 萬用戶、60 萬個客製代理。
   - **實機與合約推進**：**Lockheed Martin** 於 Grand Sky 實測 **Lion Swarm Autonomy** 單人自然語言指揮 30+ 架異質無人機、並與 OpenAI 展開 F-35 感測物理與 LAIC 安全基準合作；**AeroVironment** 獲 USAF **$1,293 萬** LOCUST X3 AI 雷射 C-UAS 合約；**Anduril** 獲英國陸軍 **2,700 萬英鎊 Project NYX** 忠誠僚機旋翼機原型合約；**Shield AI** 完成全尺寸 **X-BAT 001** F110 地面試車並與荷蘭簽署工業參與協議；**DARPA** 接連發布 **SCOPE**（DDIL 語義通訊）、**Albatross**（Jetson/PX4 實飛整合 RFI）與 **Maritime MASCAL** RFI。
   - **台灣動態**：國防部 **MND/DIO** 報導花蓮基地接裝首批 **2 架 MQ-9B** 無人機、視導 MOA EXPO 強調輕量化飛控智慧化與多感測整合，並追蹤法國 FADN 掃雷 **AI MiMap** 與 MQ-1C ER；**亞創中心** 12/09 舉行無人機模組技術交流會；**Microsoft Azure 台灣北部（Taiwan North）** 雲端區域正式 GA 啟用。

2. **前沿實驗室、機速攻防與確定性治理落地**
   - **模型與 MCP 標準**：OpenAI 推出 **GPT-6.3 Astra**（原生音視訊感知＋24h 持久模式、Terminal-Bench 4.1 67.3% / $4.40，登陸 Bedrock GA）、CryoAnalysisBench 與 Mazda 撞擊模擬；Anthropic 發布 **Claude Duet** 開放 150+ 國、**Async Tools GA**、**WAG** OAuth 代理授權標準，並在 Risk Report 將自動化 AI 研發調為 **Uncertain**；Meta 發表 **Muse Ember 1.1**（$0.077 降本半數）與開源 113,000 小時 **Universal Brain Model**；Google DeepMind 推出 **AlphaFold Kinome**（1.5 億筆預測）、**Nano Banana 3** 與 **Gemini Transcribe Live 1**。
   - **機速攻防逼近與外圍控制**：Mozilla 以 **GPT-6 Cyber** 三週於 Firefox 檢出 **146 項漏洞**、**Claude Mythos Preview** 達 **72.4%** 利用率、**ARTEX** 框架 3 小時奪雲端高權限、**CyberStrikeAI** 13 分鐘入侵三台主機，推動 Microsoft 總裁呼籲 2027 H1 通過聯邦 AI 安全法、**NIST SI RMF 2.0** 草案公開徵詢、**AWS KMS ML-KEM** 與 **Azure PQC TLS 1.3** 同日落地，以及 **Google Cloud Skills Scan**、**ADK Decision Models**（$0.027/1K 呼叫）、**AWS AgentCore Gateway / Strands Box** 與 **Azure 每次呼叫獨立 MCP 工作階段**全面取代脆弱的提示詞護欄。

3. **資本市場、算力經濟與供應鏈訊號**
   - **算力經濟與財務訊號**：**WSJ** 報導 **NVIDIA** 因內控重大缺失延後季度財報；**OpenAI** IPO 前將北極星指標轉向「時間折現營收」並首度揭露真實推論用水用電遙測，同時與全球對沖基金 **Millennium** 簽署多年期擴約；數位商業則呈現結構劇變（Shopify AI 導購訂單年增 3.3×、Beehiiv 30 天 AI 爬蟲 4.48 億次對比人類 5.8 萬次，Elad Gil 指資本與認知勞動加速互換）。
   - **單位成本壓縮與電子報缺口**：企業推論透過路由、快取與專用推理加速劇烈降本（Gemini 4 Neon 省 50%–80%、ADK Decision Models $0.027/1K、Meta ASEA 達成 2/3 容量效率目標、NVIDIA Nemotron 3.5 Super VL+Dynamo 於 B200 提升 8× 服務容量）。（註：`Gmail personal` 僅週一 12/07 連線成功，12/08–12/13 因缺乏有效 OAuth 憑證標記 `failed`，故本週缺乏《財報狗》等電子報之台廠供應鏈補充。）

---

## 七、下週即時截止提醒（2026-12-14 起）

- **`2026-12-15`（週二 23:59:59 EST，剩 2 天）**：[DIU「Gambit (Resource Optimized Compute)」(`PROJ00667`)](https://www.diu.mil/work-with-us/submit-solution/PROJ00667) — 徵求戰術邊緣低延遲運算編排層，支援 DDIL 斷續網路與跨密級（IL2–IL7）節點動態調度 SI/ML 工作負載。
- **`2026-12-17`（週四，剩 4 天）**：[DARPA-SN-27-04「Albatross」UAS 自主滑翔飛控軟體測試 RFI](https://sam.gov/workspace/contract/opp/e582b59ffd0947948e049a044d831915/view) — 徵求將支援 NVIDIA Jetson 與 PX4/Pixhawk 之自主滑翔軟體整合至 2–4 公尺級無人機測試。
- **`2026-12-18`（週五，剩 5 天）**：[DARPA-PA-27-03「DSO Pitch Day 2027」](https://sam.gov/opp/abf3c4b2ab804723a3c40ab2a1ff63c0/view)（涵蓋 AI 與替代性 PNT）；同日 **NIST SP 2400-102e2026** 對抗性 ML 意見徵詢截止；另 **`2026-12-15`** 為 NIST SI RMF 2.0 公開說明會及 Meta Muse Ember 1.1 免費試用截止日。
- **遠期追蹤**：DARPA `Maritime MASCAL` RFI（`2027-01-15`）、DARPA IPTO `AMCOM-DI / HYPER-CAP` SBIR（`2027-01-06`）、DARPA STTR `SCOPE`（`2027-02-03`）、NIST SI RMF 2.0 意見截止（`2027-02-08`）。
