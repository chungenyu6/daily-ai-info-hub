# 2026-11-30 daily-ai-info-hub 每日增量簡報（Delta · 36/36 完整版）

- **執行時間 (Cutoff)**：`2026-11-30T16:04:15-06:00`（America/Chicago）
- **設定版本**：Configuration v1.2（Local & GitHub Pages）
- **來源執行率**：`36 / 36`（`100.0%`；`14 success_results` / `22 success_empty` / `0 failed` / `0 not_queried`）
- **Venue Tracker 狀態**：使用 `config/venues.json`（`2026-11-01` 快照，26 個白名單會議）。

## Executive Summary（整合 Gmail 即時電子報、官方動態與學術增量）
1. **Gmail 即時電子報亮點（財報狗 / Latent Space / TLDR AI）**：
   - [財報狗 DRAM 產業追蹤](https://statementdog.com/industry_reports/56)（11/30 午後）：美對中管制對 2027 年 DRAM 需求削減小於 `(-1.7)%`，2027 年仍供不應求；2028 年美國資料中心建置延遲風險升高，供需將趨於平衡；長鑫存儲加速 SAQP 與 4F² 但低良率限縮供給釋放。
   - [Latent Space：Canva AI 策略](https://lspace.beehiiv.com/p/canva)（11/30 午後）：專訪 AI Research 主管 Stef Corazza，拆解自研 `Canva Craft`（3D scene graph 佈局＋9 項設計 rubric 形成 `evals -> training` 閉迴路）與視覺推理編輯模型 `Brush`，並全面透過 MCP 與 API 對外開放能力。
   - [TLDR AI 工程與驗證精選](https://saybackend.com/blog/code-mode-explained/)：整理 `Code Mode`（代理直接寫程式碼取代繁瑣 tool calls）、[AI 工具函式設計原則](https://www.nijho.lt/post/designing-functions-for-ai/) 與實驗室形式化驗證密碼庫 [Verified Garbage](https://verified-garbage.dev/posts/announcing-verified-garbage/)。
2. **UAV 無 GPS 閉迴路導航與形式化控制（Track A）**：[arXiv:2611.37888](https://arxiv.org/abs/2611.37888) 證實視覺粒子濾波於災後過時圖資（xBD）達 0.60 成功率（SLAM+A 僅 0.08）；[LEAP (`arXiv:2611.36564`)](https://arxiv.org/abs/2611.36564) 以 Lean 4 定義可行動作集並於執行前驗證；[LightDecision-1 (`arXiv:2611.37375`)](https://arxiv.org/abs/2611.37375) 透過排序等變注意力輸出校準決策機率。
3. **前沿實驗室安全與多代理認知動態（Track A）**：[Microsoft Research](https://www.microsoft.com/en-us/research/blog/forgotten-or-just-hidden-stress-testing-how-ai-models-unlearn/) 揭露微調遺忘法在對抗提示下仍有 72.8%–84.3% 洩漏率；[Anthropic](https://www.anthropic.com/research/server-firmware-vulnerability) 揭露 AI 發現之 18 年 EDK II 韌體 RCE 漏洞（`CVE-2026-97631`）；[OpenAI](https://openai.com/index/people-must-remain-in-control-of-the-future/) 提出控制權治理原則；[arXiv:2611.35547](https://arxiv.org/abs/2611.35547) 與 [arXiv:2611.35642](https://arxiv.org/abs/2611.35642) 探討多代理認知偏差與互動邊界護欄。
4. **2026 Top Venue 精選（ACL 2026 / UAI 2026）**：[ACL 2026 · MATU](https://aclanthology.org/2026.acl-long.737/) 將多代理推理軌跡組織為高階張量進行不確定性分解；[UAI 2026 · PMLR v337](https://proceedings.mlr.press/v337/kostka26a.html) 結合 Score Deviation penalty 與 Learn-Then-Test 在 2% 風險預算下將多代理幻覺控制召回率從 47.4% 提升至 71.7%。
   - **今日論文來源組成（8 篇）**：`arXiv` ×3、`Hugging Face` ×3、`Top Venue` ×2（`ACL 2026` ×1、`UAI 2026` ×1）。
5. **今日最終截止提醒（11/30）**：[DIU SWAP-USV Sprint 2 (`PROJ00721`)](https://www.diu.mil/work-with-us/submit-solution/PROJ00721)（23:59 EST，最高 $40M）與 [DARPA FLASH RFI (`DARPA-SN-27-17`)](https://www.darpa.mil/work-with-us/opportunities/darpa-sn-27-17)（17:00 EST）。
