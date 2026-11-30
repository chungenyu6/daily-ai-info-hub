# RESEARCH_PROFILE.md | 雙軌研究相關性配置與論文選輯比例

## Track A｜個人研究高度相關（Core Research Alignment）
優先關注以下四大領域，統一使用「**研究關聯**」欄位說明；**僅在確實與 CUSP 直接相關時才貼上 `CUSP` 標籤**，切勿每篇硬套：
1. **UAV / ISR / Remote Sensing / Edge AI / Robotics**：UAV/UAS/UGV、Remote Sensing、Geospatial AI、VLM、Edge AI、Autonomous Systems、Simulation-based Evaluation、GNSS-denied / Anti-spoofing。
2. **AI Reliability / UQ / Calibration**：AI Reliability、Trustworthy AI、Robustness、AI Assurance、UQ、Calibration、Semantic Entropy、Confidence Estimation。
3. **Multi-Agent Reasoning / Routing**：Collective Uncertainty、Multi-agent Reasoning/Debate、Metacognition、Adaptive Routing。
4. **Falsification / Agent Safety**：Hallucination、Failure Detection、Falsification、Stress Testing、Failure Discovery、Fault Injection、Agent Safety。

## Track B｜整體 AI 研究與產業趨勢（AI Research & Industry Trends）
- 追蹤 `alphaXiv`、`Hugging Face Papers` 近期高熱度論文與新興架構趨勢（例如 Recursive Transformer、Recursive Self-Improvement、Agent Distillation、Formal Verification）。
- 標註為「整體 AI 趨勢」，並明確區分已驗證實驗結果與社群未證實討論。

## 論文收錄比例、時效與 Top Venue 規則
- **每日收錄目標（軟性區間）**：每日 Research Radar 以 **4–8 篇** 為目標，原則上 **Track A 佔 60–75%、Track B 佔 25–40%**。
- **Preprint 時效視窗**：`arXiv`（72h）、`Hugging Face`（72h）、`alphaXiv`（7d）僅收錄視窗內新發布或新上榜論文。
- **Top Venue（2026 / 已發布之 2027）規則**：
  - 不受 7 天發布視窗限制，凡 `config/venues.json` 白名單頂會之 **2026 年（含已公開之 2027 年）** 正式論文，只要與 Track A 高度相關且尚未收錄於 `state/dedup_index.jsonl`，每日目標納入 **1–2 篇**（若當輪無高度相關論文則寧缺勿濫）。
  - 每篇論文必須明確標註 `source_origin`（`arXiv` / `Hugging Face` / `alphaXiv` / `Top Venue`）與具體 `venue_name`（例如 `ACL 2026`、`ICML 2026`、`UAI 2026`、`NeurIPS 2026`、`CVPR 2026`、`AAMAS 2026`），並於單日儀表板、週報及總覽首頁呈現**來源與頂會組成統計**。
