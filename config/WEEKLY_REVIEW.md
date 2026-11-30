# WEEKLY_REVIEW.md | 每週日精華摘要規範

每週日早上約 `08:20`（America/Chicago）執行（**週日 08:00 仍正常執行當日增量收集，完成後再進行每週回顧**）：

1. **回顧範圍**：讀取過去 7 天（週一至週日）`runs/YYYY-MM-DD/briefing.md` 與 `daily_ai_info_hub.html` 內的情報與 Research Radar 論文。
2. **精華篩選準則（Multi-Signal Ranking）**：
   - **Track A 研究匹配度**：優先權重給予直接對應 `RESEARCH_PROFILE.md` 四大領域（UAV/GNSS-denied、UQ/Calibration、Multi-Agent Reasoning/Routing、Falsification/Safety）且具備明確量化實證突破或理論界限證明之研究。
   - **Top Venue 優先權與跨來源熱度**：優先盤點本週收錄之 2026/2027 Top Venue 正式論文，並參考 `Hugging Face Daily Papers` 讚數、`alphaXiv` 熱榜，以及在多封電子報（`TLDR AI`、`Latent Space`、`Turing Post`）重複出現之焦點。
   - **來源組成統計與趨勢提煉（Meta-Trends）**：
     - 統計本週論文之 `source_origin` 分布（`arXiv` / `Hugging Face` / `alphaXiv` / `Top Venue`）與各頂會名稱分布（如 `ACL 2026`、`ICML 2026`、`UAI 2026` 等）。
     - 提煉 2–3 條本週宏觀趨勢結論、Top 5 精讀論文（附入選理由）與產業界／財報關鍵訊號。
3. **輸出檔案**：存於 `runs/weekly-YYYY-Www/`，包含 `weekly_digest.md` 與供首頁讀取之 `weekly_digest.json`（含 `title`、`window`、`source_breakdown`、`venue_breakdown`、`meta_trends`、`top_papers` 欄位），隨後執行 `python3 scripts/build_portal.py` 更新至總覽首頁 `index.html`。
4. **隱私與驗證**：輸出前須通過 `scripts/validate.py` 與 `scripts/privacy_audit.py`。
