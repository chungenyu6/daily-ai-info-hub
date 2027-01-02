# 2027-01-02 daily-ai-info-hub 每日增量簡報（Delta · 43/45 成功 / 2 項降級）

- **執行時間 (Cutoff)**：`2027-01-02T08:00:03-06:00`（America/Chicago / `14:00:03 UTC` / `09:00:03 EST` / `22:00:03 CST 台灣時間`）
- **設定版本**：`AGENTS.md` v1.4 / `config/AOS.md` v1.5（`SOURCES.yaml` 45 項來源）
- **來源執行率**：`43 / 45`（`95.6%`；`16 success_results` / `27 success_empty` / `2 failed` / `0 not_queried`；**Gmail personal** 電子報全量抽取並去重、9 大 Frontier Lab、3 大雲端平台、8 項商用 UAV／機器人、Hacker News、美台 12 項國防來源及 PMLR／CVF／ACL Anthology／OpenAlex／GitHub 皆成功查詢）
- **降級狀態**：共 2 項學術端點標記為 `failed`：`OpenReview`（API 回傳 HTTP 403 `ChallengeRequiredError`，依規範不繞過反爬驗證）與 `Semantic Scholar`（Graph API 持續回傳 HTTP 429 Too Many Requests）。`Anthropic`、`Google DeepMind`、`Meta`、`Microsoft`、`AllenAI / Ai2 Blog` 與 `Shield AI` 依 `AOS.md` §2.1 經合法公開替代路徑／`search_web` 完成交叉驗證；`Hacker News` 因 `hnrss.org` 逾時改以官方 Firebase API 取得。
- **Venue Tracker 狀態**：線上檢查 `conference_tracker.md` 成功（HTTP 200，`Last updated: 2026-12-27`，與本地 `config/venues.json` 26 個白名單頂會 25/26 吻合，僅 NAACL 未列於 2026/2027 表格）。

## Executive Summary（依固定分類排序：Frontier Lab → Reliability → 產品/基建/財務趨勢 → 國防與即將截止提醒最末 → Research Radar）
1. **Frontier Lab Research（#1）**：
   - [Hugging Face Blog（harness-hub）：以強化學習訓練 Inkling-2-Mini 撰寫動畫著色器](https://huggingface.co/blog/harness-hub/inkling-2-mini-shaders)：結合檢查清單與成對裁判模型，將可用 4 秒動畫生成率由 54% 提升至 96%。
   - [Meta 開源 `facebookresearch/rml-agent`（DEC-MEM / REPRISE）](https://github.com/facebookresearch/rml-agent)：協助自主科研代理排查失敗實驗真正原因並重測驗證正向結果。
2. **AI Reliability / Eval / Safety（#2）**：
   - [Anthropic 正式披露 Sift 資料誤傳事件並啟動全供應商稽核](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider)：承認網頁與桌面版對話／專案標題及部分行動版位置曾誤傳至反詐欺供應商 Sift（API／託管服務與 CLI 版 Claude Code 未受影響）。
   - [ChatGPT Desktop 實測關閉訓練與遙測後仍上傳最高 1 MiB 本地程式碼變更](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)：逆向與 HTTPS 攔截驗證即使停用分析設定仍明文上傳未提交程式碼。
   - [八大實驗室簽署白宮協議承諾聘請外部安全稽核](https://www.semafor.com/article/12/31/2026/ai-labs-hire-outside-safety-auditors-under-white-house-accord)、[AI Auditors 240 次實測證實「先獨立審查、再比對」抓錯率 96.6% 優於全程蜂群討論](https://blog.jyotiska.in/i-shut-down-my-agent-swarm-harness/)、[Gemini 4 Neon 2 檢出 Linux 核心遺漏漏洞](https://news.sulat.com/2026/12/31/gemini-neon-2-linux-kernel/)，以及 [Antithesis 開源 Web／終端 UI 自主屬性測試工具 `antithesishq/bombadil`（+477 stars）](https://github.com/antithesishq/bombadil)。
3. **UAV / Robotics（商用／搜救／自主）（#3）**：
   - 8 項商用 UAV／機器人來源（`IEEE Spectrum Robotics`、`DJI Enterprise Insights`、`Unitree`、`Agibot`、`Figure AI`、`Skild AI`、`Skydio`、`AeroVironment`）經檢查與跨日去重後本輪無 24h 淨新增（`DJI` 消防 DFR 指南已於昨日 01-01 收錄）。
4. **企業與產品、Cloud / 基礎設施、產業財務 & 趨勢（含 HN ≥ 200 分 3 則訊號）**：
   - 產品與開源：[River-1-Base 2.66T 開源權重模型（4 人團隊 57% MFU 訓練，1M 上下文）](https://river.ai/river-1-base)、[阿里巴巴 AgentScope Piccolo 1.5 決策模型（4B/9B/27B）](https://news.sulat.com/2027/01/01/piccolo-1-5)，以及 GitHub Trending 淨新增 [storytold/craft-anything](https://github.com/storytold/craft-anything)、[hindsightai/hindsight](https://github.com/hindsightai/hindsight)、[Tencent/WeKnora](https://github.com/Tencent/WeKnora)。
   - 雲端與基建：[AWS EBS Adaptive Volumes（gp3a / io2a）結合 AWS Transform 依實際儲存量計費](https://aws.amazon.com/blogs/machine-learning/reduce-block-storage-costs-with-amazon-ebs-adaptive-volumes-and-aws-transform/)、[cheaper-inference/OmniRoute 多模型智慧路由與 Token 壓縮閘道（+481 stars）](https://github.com/cheaper-inference/OmniRoute)、[Baseten Trusted Access 受控推論申請](https://www.baseten.co/blog/introducing-baseten-trusted-access/) 與 [Blood 語言垂直整合標準函式庫](https://news.sulat.com/2027/01/01/blood-standard-library/)。
   - 趨勢與財經（含 **HN ≥ 200 分 3 則**）：HN 熱議 [ChatGPT Desktop 遙測繞過（1,497 分）](https://news.ycombinator.com/item?id=51133672)、[River-1-Base 2.66T 開源（1,132 分）](https://news.ycombinator.com/item?id=51136885) 與 [Simon Willison《2026 in LLMs》（338 分）](https://news.ycombinator.com/item?id=51154827)；搭配 [Sebastian Raschka《The State of LLMs 2026》](https://magazine.sebastianraschka.com/p/the-state-of-llms-2026)、[Aaron Levie 2027 企業 AI 擴散](https://threadreaderapp.com/thread/2138684821333537222.html)、[Dean W. Ball 算力工業化與治理落差](https://www.hyperdimensional.co/p/the-time-you-didnt-hear) 與 [Tim Pearce 2026 中文 AI 訪談精選](https://teapearce.github.io/blog/zhongwenpodcasts/)。
5. **國防與徵案動態（置於最末，上限 1–2 則 · 7 日內即將截止提醒）**：
   - [【即將截止 01-06】USAF Direct-to-Phase II SBIR《分散式非動能效應之協同自主無人機（DAF27BZ02-DV019）》等 4 項 UAV 自主案](https://www.dodsbirsttr.mil/submissions/solicitation-documents/active-solicitations)：將於 `2027-01-06 12:00 PM ET` 截標，徵求 DDIL 環境多機協同自主任務分配與 TRL 7 實飛驗證。
   - [【即將截止 01-06】DARPA IPTO 兩項 AI 自主決策 SBIR（AMCOM-DI `DPA27BZ02-DV002` 與 HYPER-CAP `DPA27BZ02-DV001`）](https://www.darpa.mil/work-with-us/opportunities/dpa27bz02-dv002)：將於 `2027-01-06 12:00 PM ET` 截標，聚焦多域非同步 ISR 後設認知調度與超維神經符號規劃。
6. **Research Radar 雙軌新增論文（8 篇全文驗證：Track A ×6 / Track B ×2）**：
   - **今日論文來源組成**：`Top Venue` ×2（`ICML 2026` ×1、`NeurIPS 2026` ×1）、`alphaXiv` ×2、`arXiv` ×2、`Hugging Face` ×2。
   - **Top Venue 精選**：[ICML 2026 · RedDebate](https://proceedings.mlr.press/v306/asad26a.html)（多代理紅隊辯論與長期護欄記憶，開源）與 [NeurIPS 2026 · CLIFT](https://neurips.cc/virtual/2026/poster/150357)（Mondrian-ACI 共形自我驗證與測試時擴展，CUSP）。
   - **Preprint 精選**：Track A 收錄 [DeSimplex 不確定性執行期安全架構 (`alphaXiv:2612.47515`，CUSP／四旋翼 UAV 實機)](https://www.alphaxiv.org/abs/2612.47515)、[Robust-RSI 自主模型訓練故障修復基準 (`alphaXiv:2612.50976`，開源)](https://www.alphaxiv.org/abs/2612.50976)、[GraphMeta 寫碼前多代理交接蛻變測試 (`arXiv:2612.51150`，開源)](https://arxiv.org/abs/2612.51150) 與 [Two Parsers, One Tool Call 代理治理層解析差異 (`arXiv:2612.50997`)](https://arxiv.org/abs/2612.50997)；Track B 收錄 [SkyCUA 即時雙速電腦操作代理 (`HF:2612.48821`，113↑，開源)](https://huggingface.co/papers/2612.48821) 與 [ABForge 審計迴圈消融實驗推理 (`HF:2612.49973`，30↑，開源)](https://huggingface.co/papers/2612.49973)。
