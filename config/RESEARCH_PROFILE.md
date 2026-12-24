# RESEARCH_PROFILE.md | 雙軌研究相關性配置、來源排序與論文選輯比例

## Track A｜個人研究高度相關（Core Research Alignment）
優先關注以下五大核心領域，統一使用「**研究關聯**」欄位說明；**僅在確實與 CUSP 直接相關時才貼上 `CUSP` 標籤**，切勿每篇硬套：
1. **AI Reliability / UQ / Calibration**：AI Reliability、Trustworthy AI、Robustness、AI Assurance、UQ、Calibration、Semantic Entropy、Confidence Estimation。
2. **Recursive Self-Improvement (RSI)**：遞迴自我改進、Self-Evolving Agents、Harness–Policy Co-Evolution、Automated Red-Teaming / Verification Loops、Self-Training / Bootstrapping、Equal-Budget Self-Improvement。
3. **Multi-Agent Systems & Agent Swarms**：多代理系統與代理蜂群、Swarm Orchestration / Routing、Collective Uncertainty、Multi-Agent Reasoning / Debate、Metacognition、Adaptive Routing、UAV / Robotic Swarms。
4. **UAV / Robotics / Embodied AI / Remote Sensing / Edge AI**：商用／搜救／巡檢無人機、人形與具身機器人（美／中／歐代表生態）、Remote Sensing、Geospatial AI、VLM、Edge AI、Autonomous Systems、Simulation-based Evaluation、GNSS-denied / Anti-spoofing。
5. **Falsification / Agent Safety**：Hallucination、Failure Detection、Falsification、Stress Testing、Failure Discovery、Fault Injection、Agent Safety。

## Track B｜整體 AI 研究與工程趨勢（AI Research & Industry Trends）
- 追蹤 `alphaXiv`、`Hugging Face Papers` 近期高熱度論文與新興架構趨勢（例如 Recursive Transformer、Agent Distillation、Formal Verification、World-Action Models）。
- 搭配 **`Hacker News`（≥ 200 points）** 篩選每日 **1–3 則** 與 AI／Agent／Robotics／Safety／RSI 相關的熱門工程趨勢訊號，併入「`產業財務 & 趨勢`」，不獨立拉成大版面。
- 標註為「整體 AI 趨勢」，並明確區分已驗證實驗結果與社群未證實討論。

## Frontier Lab 技術部落格與國防減量規範
- **Frontier Lab Research**：OpenAI、Anthropic、Google DeepMind、Meta、NVIDIA、Hugging Face Blog、Berkeley BAIR Blog、AllenAI / Ai2 Blog 之**技術研究文**（非純產品行銷稿），置於每日 `今日增量總覽` **第 1 個分類**獨立呈現（不與 `Research Radar` 學術論文重複）。
- **每日 `今日增量總覽` 固定分類順序**：
  1. `Frontier Lab Research`
  2. `AI Reliability / Eval / Safety`
  3. `UAV / Robotics（商用／搜救／自主）`
  4. `企業與產品`
  5. `Cloud / 基礎設施`
  6. `產業財務 & 趨勢`
  7. `國防與徵案動態`（**置於最末，每日最多 1–2 則**真正與無人機／自主飛行／反無人機 AI 相關之重點；過濾瑣碎 RFI 延期、純合約金額與採購流程細節）

## 論文收錄比例、時效與 Top Venue 規則
- **每日收錄目標（軟性區間）**：每日 Research Radar 以 **4–8 篇** 為目標，原則上 **Track A 佔 60–75%、Track B 佔 25–40%**。
- **Preprint 時效視窗**：`arXiv`（72h）、`Hugging Face`（72h）、`alphaXiv`（7d）僅收錄視窗內新發布或新上榜論文。
- **Top Venue（2026 / 已發布之 2027）規則**：
  - 不受 7 天發布視窗限制，凡 `config/venues.json` 白名單頂會之 **2026 年（含已公開之 2027 年）** 正式論文，只要與 Track A 高度相關且尚未收錄於 `state/dedup_index.jsonl`，每日目標納入 **1–2 篇**（若當輪無高度相關論文則寧缺勿濫）。
  - 每篇論文必須明確標註 `source_origin`（`arXiv` / `Hugging Face` / `alphaXiv` / `Top Venue`）與具體 `venue_name`（例如 `ACL 2026`、`ICML 2026`、`UAI 2026`、`NeurIPS 2026`、`CVPR 2026`、`AAMAS 2026`），並於單日儀表板、週報及總覽首頁呈現**來源與頂會組成統計**。
