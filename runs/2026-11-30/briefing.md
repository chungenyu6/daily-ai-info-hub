# 2026-11-30 daily-ai-info-hub 每日增量簡報（Delta）

- **執行時間 (Cutoff)**：`2026-11-30T14:54:50-06:00`（America/Chicago）
- **設定版本**：Configuration v1.2（Local & GitHub Pages）
- **降級警示**：`Gmail personal` 因本地端尚未設定 `google-workspace` MCP OAuth 憑證（缺少 `client_secret.json`），標記為 `failed`；`Venue Tracker` 使用 `2026-11-01` 快照（26 個白名單會議）。
- **來源執行率**：`35 / 36`（`97.2%`；`13 success_results` / `22 success_empty` / `1 failed` / `0 not_queried`）。

## Executive Summary（僅列相較既有 14 筆索引之新增增量）
1. **UAV 無 GPS 閉迴路導航（Track A）**：[arXiv:2611.37888](https://arxiv.org/abs/2611.37888) 證明僅靠基礎模型視覺描述子粒子濾波與過時遙感參考圖即可完成閉迴路無 GPS 導航，於災後嚴重變動圖資（xBD）成功率達 0.60，遠勝 SLAM+A（0.08）。
2. **形式化驗證、校準決策與機器遺忘壓力測試（Track A）**：[Microsoft Research](https://www.microsoft.com/en-us/research/blog/forgotten-or-just-hidden-stress-testing-how-ai-models-unlearn/) 揭露主流微調遺忘法在對抗提示下仍有 72.8%–84.3% 洩漏率；[LEAP (`arXiv:2611.36564`)](https://arxiv.org/abs/2611.36564) 以 Lean 4 定義可行動作集並於執行前驗證；[LightDecision-1 (`arXiv:2611.37375`)](https://arxiv.org/abs/2611.37375) 透過排序不變注意力與強化學習實現校準的單次多模態決策。
3. **多代理認知動態與互動邊界安全（Track A）**：[arXiv:2611.35547](https://arxiv.org/abs/2611.35547) 量化社會影響力與認知能力錯位如何放大集體錯誤；[arXiv:2611.35642](https://arxiv.org/abs/2611.35642) 提出不互信多代理環境下的簽章共享紀錄與型別規則邊界護欄（CoordX World）。
4. **前沿實驗室安全與雲端動態**：[Anthropic Frontier Red Team](https://www.anthropic.com/research/server-firmware-vulnerability) 揭露利用內部研究模型發現之 18 年伺服器韌體 RCE 漏洞（`CVE-2026-97631`）；[OpenAI](https://openai.com/index/people-must-remain-in-control-of-the-future/) 發布超智慧治理原則並提出以 perplexity 作為能力監控參考；[Amazon S3](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-intelligent-tiering-default-storage-class/) 支援設 Intelligent-Tiering 為預設儲存類別。
5. **今日最終截止提醒（11/30）**：[DIU SWAP-USV Sprint 2 (`PROJ00721`)](https://www.diu.mil/work-with-us/submit-solution/PROJ00721)（23:59 EST，最高 $40M）與 [DARPA FLASH RFI (`DARPA-SN-27-17`)](https://www.darpa.mil/work-with-us/opportunities/darpa-sn-27-17)（17:00 EST）今日截止。
