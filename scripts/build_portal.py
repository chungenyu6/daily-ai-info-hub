"""Build the root index.html portal from all runs/YYYY-MM-DD/daily_ai_info_hub.html outputs."""
from datetime import datetime
from pathlib import Path
import csv
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from gist_sync import GIST_SYNC_JS  # noqa: E402

WEEKDAYS_ZH = ["週一", "週二", "週三", "週四", "週五", "週六", "週日"]
KNOWN_VENUES = [
    "NeurIPS", "ICML", "ICLR", "AAAI", "IJCAI", "UAI", "AISTATS", "AAMAS",
    "CVPR", "ICCV", "ECCV", "WACV", "BMVC", "ACL", "EMNLP", "NAACL", "EACL",
    "COLM", "RSS", "CoRL", "ICRA", "IROS", "MLSys", "KDD", "ECML-PKDD", "MILCOM",
]


def classify_paper_origin(paper: dict) -> tuple[str, str]:
    explicit_origin = paper.get("source_origin")
    explicit_venue = paper.get("venue_name")
    venue_text = f"{paper.get('venue', '')} {paper.get('url', '')} {paper.get('status', '')}"

    venue_name = explicit_venue or ""
    if not venue_name:
        for v in KNOWN_VENUES:
            m = re.search(rf"\b{re.escape(v)}(?:\s+(?:202[67]))?\b", venue_text)
            if m:
                yr = re.search(r"202[67]", venue_text)
                venue_name = f"{v} {yr.group(0)}" if yr else v
                break

    if explicit_origin in {"arXiv", "Hugging Face", "alphaXiv", "Top Venue"}:
        origin = explicit_origin
    elif venue_name or paper.get("status") in {"Peer-reviewed", "Workshop"}:
        origin = "Top Venue"
    elif "huggingface.co" in venue_text.lower() or "hf " in venue_text.lower() or "hugging face" in venue_text.lower():
        origin = "Hugging Face"
    elif "alphaxiv" in venue_text.lower():
        origin = "alphaXiv"
    elif "arxiv" in venue_text.lower():
        origin = "arXiv"
    else:
        origin = paper.get("status") or "Other"

    return origin, venue_name


def extract_js_array(html_text: str, var_name: str) -> list[dict]:
    match = re.search(rf"const\s+{re.escape(var_name)}\s*=\s*(\[[\s\S]*?\]);", html_text)
    if not match:
        return []
    js_expr = match.group(1)
    script = "const data = " + js_expr + "; process.stdout.write(JSON.stringify(data));"
    out = subprocess.check_output(["node", "-e", script], text=True)
    return json.loads(out)


def extract_bookmark_key(html_text: str, date_str: str) -> str:
    m = re.search(r'BOOKMARK_STORAGE_KEY\s*=\s*"([^"]+)"', html_text)
    if m:
        return m.group(1)
    m = re.search(r'localStorage\.getItem\("([^"]+)"\)', html_text)
    if m:
        return m.group(1)
    return f"daily_ai_info_hub_bookmarks_{date_str.replace('-', '')}"


def extract_coverage_summary(run_dir: Path, html_text: str) -> tuple[str, int, int, int]:
    cov_path = run_dir / "coverage.csv"
    if cov_path.is_file():
        rows = list(csv.DictReader(cov_path.open(encoding="utf-8")))
        total = len(rows)
        ok_res = sum(1 for r in rows if r["status"] == "success_results")
        ok_emp = sum(1 for r in rows if r["status"] == "success_empty")
        failed = sum(1 for r in rows if r["status"] == "failed")
        queried = ok_res + ok_emp
        return f"{queried} / {total}", ok_res, ok_emp, failed
    m = re.search(r"來源查詢率</div>\s*<div[^>]*>([^<]+)</div>", html_text)
    rate = m.group(1).strip() if m else "38 / 38"
    parts = re.findall(r"\d+", rate)
    queried = int(parts[0]) if len(parts) >= 1 else 38
    total = int(parts[1]) if len(parts) >= 2 else 38
    return rate, 0, queried, max(0, total - queried)


def extract_summary_snippet(run_dir: Path, html_text: str) -> str:
    m = re.search(
        r'<div class="bg-white border border-slate-200 rounded-xl p-4 sm:p-5 shadow-sm">[\s\S]*?<p[^>]*>([\s\S]*?)</p>',
        html_text,
    )
    if m:
        plain = re.sub(r"<[^>]+>", "", m.group(1))
        plain = " ".join(plain.split())
        return plain[:220] + ("…" if len(plain) > 220 else "")
    brief = run_dir / "briefing.md"
    if brief.is_file():
        lines = [ln.strip() for ln in brief.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
        return " ".join(lines[:3])[:220]
    return ""


def collect_runs() -> list[dict]:
    runs = []
    for html_path in sorted(ROOT.glob("runs/????-??-??/daily_ai_info_hub.html"), reverse=True):
        run_dir = html_path.parent
        date_str = run_dir.name
        try:
            weekday = WEEKDAYS_ZH[datetime.strptime(date_str, "%Y-%m-%d").weekday()]
        except ValueError:
            weekday = ""
        html_text = html_path.read_text(encoding="utf-8")
        briefing_items = extract_js_array(html_text, "BRIEFING_ITEMS")
        radar_papers = extract_js_array(html_text, "RADAR_PAPERS")
        for rp in radar_papers:
            origin, vname = classify_paper_origin(rp)
            rp["source_origin"] = origin
            rp["venue_name"] = vname
        bookmark_key = extract_bookmark_key(html_text, date_str)
        coverage_rate, ok_res, ok_emp, failed = extract_coverage_summary(run_dir, html_text)
        summary_snippet = extract_summary_snippet(run_dir, html_text)

        runs.append(
            {
                "date": date_str,
                "weekday": weekday,
                "path": f"runs/{date_str}/daily_ai_info_hub.html",
                "briefing_md": f"runs/{date_str}/briefing.md" if (run_dir / "briefing.md").is_file() else None,
                "bookmark_key": bookmark_key,
                "coverage_rate": coverage_rate,
                "success_results": ok_res,
                "success_empty": ok_emp,
                "failed": failed,
                "briefing_count": len(briefing_items),
                "radar_count": len(radar_papers),
                "summary_snippet": summary_snippet,
                "briefing_items": briefing_items,
                "radar_papers": radar_papers,
            }
        )
    return runs


def collect_weekly_digests() -> list[dict]:
    digests = []
    for wdir in sorted(ROOT.glob("runs/weekly-*"), reverse=True):
        if not wdir.is_dir():
            continue
        json_path = wdir / "weekly_digest.json"
        if json_path.is_file():
            try:
                obj = json.loads(json_path.read_text(encoding="utf-8"))
                obj["week_id"] = wdir.name
                obj["md_path"] = f"runs/{wdir.name}/weekly_digest.md" if (wdir / "weekly_digest.md").is_file() else None
                digests.append(obj)
                continue
            except json.JSONDecodeError:
                pass
        files = [f"runs/{wdir.name}/{p.name}" for p in sorted(wdir.iterdir()) if p.is_file()]
        digests.append({"week_id": wdir.name, "files": files})
    return digests


def collect_monthly_audits() -> list[dict]:
    audits = []
    for mdir in sorted(ROOT.glob("runs/monthly-*"), reverse=True):
        if mdir.is_dir():
            files = [f"runs/{mdir.name}/{p.name}" for p in sorted(mdir.iterdir()) if p.is_file()]
            audits.append({"name": mdir.name, "files": files})
    return audits


def load_system_alerts() -> dict:
    p = ROOT / "state/system_alerts.json"
    if p.is_file():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            pass
    return {"checked_at": None, "oauth": {"status": "unknown", "age_days": None, "testing_days_left": None}, "privacy_passed": True, "public_files_scanned": 0, "alerts": []}


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>daily-ai-info-hub · AI 情報與研究雷達總覽首頁</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Noto+Sans+TC:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <script src="https://cdn.tailwindcss.com/3.4.17"></script>
  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
  <style>
    body { font-family: 'Inter', 'Noto Sans TC', sans-serif; background: #f8fafc; color: #0f172a; }
    .tab-btn-active { background: #0f172a; color: #ffffff; }
    .tab-btn-idle { background: #ffffff; color: #475569; }
    .tab-btn-idle:hover { background: #f1f5f9; color: #0f172a; }
  </style>
</head>
<body class="min-h-screen flex flex-col">
  <header class="bg-slate-900 text-white border-b border-slate-800">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 py-5 flex flex-col gap-4 lg:flex-row lg:items-center lg:justify-between">
      <div>
        <div class="flex flex-wrap items-center gap-2 mb-1">
          <span class="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
            daily-ai-info-hub · Portal
          </span>
          <span class="px-2.5 py-0.5 rounded-full text-xs font-medium bg-sky-500/20 text-sky-300 border border-sky-500/30" id="badgeLatestDate">
            最新更新：__LATEST_DATE__
          </span>
          <span class="px-2.5 py-0.5 rounded-full text-xs font-medium bg-slate-800 text-slate-300 border border-slate-700" id="badgeHealthPill">
            系統健康檢查載入中...
          </span>
        </div>
        <h1 class="text-xl sm:text-2xl font-bold tracking-tight">daily-ai-info-hub 情報與研究總覽中心</h1>
        <p class="text-xs sm:text-sm text-slate-400 mt-0.5">
          一站式回顧每日互動儀表板、每週精華摘要、跨日收藏庫、論文來源／Top Venue 統計與全文檢索
        </p>
      </div>
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-2.5 text-left">
        <div class="bg-slate-800/80 border border-slate-700 rounded-lg px-3 py-2">
          <div class="text-[11px] text-slate-400">已歸檔天數</div>
          <div class="text-lg font-bold text-white" id="kpiTotalDays">0</div>
        </div>
        <div class="bg-slate-800/80 border border-slate-700 rounded-lg px-3 py-2">
          <div class="text-[11px] text-slate-400">累積情報增量</div>
          <div class="text-lg font-bold text-emerald-400" id="kpiTotalBriefing">0</div>
        </div>
        <div class="bg-slate-800/80 border border-slate-700 rounded-lg px-3 py-2">
          <div class="text-[11px] text-slate-400">累積論文雷達</div>
          <div class="text-lg font-bold text-sky-400" id="kpiTotalRadar">0</div>
        </div>
        <div class="bg-slate-800/80 border border-slate-700 rounded-lg px-3 py-2">
          <div class="text-[11px] text-slate-400">跨日已收藏</div>
          <div class="text-lg font-bold text-amber-400" id="kpiTotalSaved">0</div>
        </div>
      </div>
    </div>
  </header>

  <div id="hubAlertsContainer" class="hidden border-b"></div>

  <nav class="bg-white border-b border-slate-200 sticky top-0 z-20">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 py-2.5 flex flex-wrap items-center justify-between gap-2">
      <div class="flex flex-wrap gap-2" role="tablist">
        <button type="button" data-tab="archive" class="tab-btn tab-btn-active px-3.5 py-2 rounded-lg text-xs sm:text-sm font-semibold transition">
          📅 每日儀表板回顧
        </button>
        <button type="button" data-tab="weekly" class="tab-btn tab-btn-idle px-3.5 py-2 rounded-lg text-xs sm:text-sm font-semibold transition border border-slate-200">
          ✨ 每週精華摘要
        </button>
        <button type="button" data-tab="saved" class="tab-btn tab-btn-idle px-3.5 py-2 rounded-lg text-xs sm:text-sm font-semibold transition border border-slate-200">
          ★ 跨日收藏庫 (<span id="tabSavedCount">0</span>)
        </button>
        <button type="button" data-tab="search" class="tab-btn tab-btn-idle px-3.5 py-2 rounded-lg text-xs sm:text-sm font-semibold transition border border-slate-200">
          🔍 跨日檢索與論文庫
        </button>
        <button type="button" data-tab="trends" class="tab-btn tab-btn-idle px-3.5 py-2 rounded-lg text-xs sm:text-sm font-semibold transition border border-slate-200">
          📊 來源統計與月度稽核
        </button>
      </div>
      <div class="flex flex-wrap items-center gap-2">
        <button type="button" id="btnOpenSyncModal"
           class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-white text-slate-700 hover:bg-slate-100 border border-slate-200 transition">
          <span id="syncStatusDot" class="w-2 h-2 rounded-full bg-slate-300"></span>
          <span id="syncStatusLabel">☁ 跨裝置同步</span>
        </button>
        <a id="btnOpenLatestTab" href="__LATEST_PATH__" target="_blank" rel="noopener noreferrer"
           class="px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-100 text-slate-800 hover:bg-slate-200 border border-slate-200 transition">
          獨立分頁開啟最新日報 ↗
        </a>
      </div>
    </div>
  </nav>

  <main class="max-w-7xl w-full mx-auto px-4 sm:px-6 py-6 flex-1">
    <section id="tab-archive" class="space-y-5">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5">
        <aside class="lg:col-span-4 space-y-3">
          <div class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm">
            <div class="flex items-center justify-between mb-2">
              <h2 class="text-sm font-bold text-slate-900">歷史執行日期列表</h2>
              <span class="hidden lg:inline text-[11px] text-slate-500">點選切換預覽</span>
              <span class="lg:hidden text-[11px] text-slate-500">點擊卡片開啟當日日報</span>
            </div>
            <input id="archiveDateSearch" type="search" placeholder="篩選日期或摘要關鍵字..." class="w-full px-3 py-1.5 text-xs border border-slate-300 rounded-lg mb-3 focus:outline-none focus:ring-2 focus:ring-slate-900" />
            <div id="archiveDateList" class="space-y-2.5 lg:max-h-[72vh] lg:overflow-y-auto lg:pr-1"></div>
          </div>
        </aside>

        <div class="hidden lg:block lg:col-span-8 space-y-3">
          <div class="bg-white border border-slate-200 rounded-xl px-4 py-3 shadow-sm flex flex-wrap items-center justify-between gap-2">
            <div>
              <div class="text-xs text-slate-500">目前預覽日報</div>
              <div class="text-sm font-bold text-slate-900" id="viewerTitle">—</div>
            </div>
            <div class="flex flex-wrap items-center gap-2">
              <button type="button" id="btnSyncBookmarks" class="px-3 py-1.5 rounded-lg text-xs font-semibold border border-slate-300 bg-white text-slate-700 hover:bg-slate-50">
                ↻ 同步收藏狀態
              </button>
              <a id="btnViewerExternal" href="#" target="_blank" rel="noopener noreferrer" class="px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 text-white hover:bg-slate-800">
                全螢幕／新分頁開啟 ↗
              </a>
            </div>
          </div>
          <div class="bg-white border border-slate-200 rounded-xl shadow-sm overflow-hidden">
            <iframe id="dailyViewerFrame" title="每日儀表板預覽" class="w-full h-[78vh] border-0 bg-slate-50"></iframe>
          </div>
        </div>
      </div>
    </section>

    <section id="tab-weekly" class="hidden space-y-5">
      <div class="bg-white border border-slate-200 rounded-xl p-4 sm:p-5 shadow-sm flex flex-col md:flex-row md:items-center md:justify-between gap-3">
        <div>
          <h2 class="text-base font-bold text-slate-900">每週精華摘要（Weekly Synthesis）</h2>
          <p class="text-xs text-slate-500 mt-0.5">
            每週日維持正常每日增量收集（08:00 CST）後，於 08:20 CST 回顧過去 7 天，優先彙整 2026/2027 Top Venue 正式論文、Track A 高匹配突破與跨來源熱榜，並統計本週論文來源組成。
          </p>
        </div>
        <span class="shrink-0 px-3 py-1 rounded-full text-xs font-semibold bg-sky-50 text-sky-700 border border-sky-200">
          排程：每週日 08:20 CST
        </span>
      </div>
      <div id="weeklyContent" class="space-y-5"></div>
    </section>

    <section id="tab-saved" class="hidden space-y-5">
      <div class="bg-white border border-slate-200 rounded-xl p-4 sm:p-5 shadow-sm flex flex-col md:flex-row md:items-center md:justify-between gap-3">
        <div>
          <h2 class="text-base font-bold text-slate-900">跨日收藏庫（Saved Hub）</h2>
          <p class="text-xs text-slate-500 mt-0.5">
            自動彙整您在各個每日儀表板或跨日檢索中標記的 ★ 收藏項目（儲存於本瀏覽器 localStorage，支援匯出備份跨裝置使用）。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <button type="button" id="btnExportSavedMd" class="px-3 py-1.5 rounded-lg text-xs font-semibold border border-slate-300 bg-white text-slate-700 hover:bg-slate-50">
            匯出 Markdown
          </button>
          <button type="button" id="btnExportSavedJson" class="px-3 py-1.5 rounded-lg text-xs font-semibold border border-slate-300 bg-white text-slate-700 hover:bg-slate-50">
            匯出 JSON 備份
          </button>
          <label class="px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 text-white hover:bg-slate-800 cursor-pointer">
            匯入 JSON
            <input type="file" id="inputImportSavedJson" accept=".json,application/json" class="hidden" />
          </label>
        </div>
      </div>

      <div class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <div class="flex flex-wrap gap-2">
          <select id="savedCategoryFilter" class="px-3 py-1.5 text-xs border border-slate-300 rounded-lg bg-white">
            <option value="all">全部類別</option>
          </select>
          <input id="savedSearchInput" type="search" placeholder="搜尋收藏標題、來源或筆記..." class="w-full sm:w-64 px-3 py-1.5 text-xs border border-slate-300 rounded-lg" />
        </div>
        <div class="text-xs text-slate-500">共 <span id="savedMatchCount" class="font-semibold text-slate-800">0</span> 筆已收藏</div>
      </div>

      <div id="savedCards" class="grid grid-cols-1 md:grid-cols-2 gap-4"></div>
    </section>

    <section id="tab-search" class="hidden space-y-5">
      <div class="bg-white border border-slate-200 rounded-xl p-4 sm:p-5 shadow-sm space-y-3">
        <div class="flex flex-col md:flex-row md:items-center md:justify-between gap-3">
          <div>
            <h2 class="text-base font-bold text-slate-900">跨日全文檢索與 Research Radar 總庫</h2>
            <p class="text-xs text-slate-500">一次搜尋所有歷史情報卡片與雙軌研究論文，支援依來源（arXiv / HF / alphaXiv / Top Venue）篩選並直接收藏。</p>
          </div>
          <div class="text-xs text-slate-500">符合結果：<span id="globalSearchCount" class="font-semibold text-slate-900">0</span> 筆</div>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-2.5">
          <input id="globalSearchInput" type="search" placeholder="搜尋關鍵字 (UAV, UQ, ACL...)" class="px-3 py-1.5 text-xs border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-slate-900" />
          <select id="globalTypeFilter" class="px-3 py-1.5 text-xs border border-slate-300 rounded-lg bg-white">
            <option value="all">全部類型 (情報 + 論文)</option>
            <option value="briefing">僅看每日情報卡片</option>
            <option value="radar">僅看 Research Radar 論文</option>
          </select>
          <select id="globalTrackFilter" class="px-3 py-1.5 text-xs border border-slate-300 rounded-lg bg-white">
            <option value="all">全部類別 / 軌道</option>
            <option value="core">Track A｜個人研究相關</option>
            <option value="trend">Track B｜整體 AI 趨勢</option>
            <option value="UAV / Defense AI">UAV / Defense AI</option>
            <option value="AI Reliability / Eval">AI Reliability / Eval</option>
            <option value="企業與產品">企業與產品</option>
            <option value="Cloud / 基礎設施">Cloud / 基礎設施</option>
            <option value="產業財務">產業財務</option>
            <option value="即將截止提醒">即將截止提醒</option>
          </select>
          <select id="globalOriginFilter" class="px-3 py-1.5 text-xs border border-slate-300 rounded-lg bg-white">
            <option value="all">全部論文來源</option>
            <option value="Top Venue">Top Venue (頂會論文)</option>
            <option value="arXiv">arXiv</option>
            <option value="Hugging Face">Hugging Face</option>
            <option value="alphaXiv">alphaXiv</option>
          </select>
          <select id="globalDateFilter" class="px-3 py-1.5 text-xs border border-slate-300 rounded-lg bg-white">
            <option value="all">全部日期</option>
          </select>
        </div>
      </div>

      <div id="globalSearchCards" class="grid grid-cols-1 md:grid-cols-2 gap-4"></div>
    </section>

    <section id="tab-trends" class="hidden space-y-5">
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <div class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm">
          <h3 class="text-sm font-bold text-slate-900 mb-3">跨日情報與論文雷達增量趨勢</h3>
          <div class="relative h-72"><canvas id="chartPortalDaily"></canvas></div>
        </div>
        <div class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm">
          <h3 class="text-sm font-bold text-slate-900 mb-3">累積情報主題分布</h3>
          <div class="relative h-72"><canvas id="chartPortalTopics"></canvas></div>
        </div>
        <div class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm">
          <h3 class="text-sm font-bold text-slate-900 mb-3">論文來源組成統計 (arXiv / HF / alphaXiv / Top Venue)</h3>
          <div class="relative h-72"><canvas id="chartPaperOrigins"></canvas></div>
        </div>
        <div class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm">
          <h3 class="text-sm font-bold text-slate-900 mb-3">Top Venue 頂會論文分布 (2026 / 2027)</h3>
          <div class="relative h-72"><canvas id="chartTopVenues"></canvas></div>
        </div>
      </div>

      <div class="bg-white border border-slate-200 rounded-xl p-4 sm:p-5 shadow-sm space-y-3">
        <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2">
          <div>
            <h3 class="text-sm font-bold text-slate-900">每月 28 號覆蓋率與隱私安全稽核報告 (Monthly Audits)</h3>
            <p class="text-xs text-slate-500">依據《MONTHLY_REVIEW.md》，每月 28 號 08:15 CST 自動執行來源覆蓋統計、隱私與公開資料雙重檢查及本地壓縮封存。</p>
          </div>
          <span class="px-2.5 py-1 rounded-full text-xs font-medium bg-slate-100 text-slate-700">下次自動稽核：每月 28 號</span>
        </div>
        <div id="monthlyAuditList" class="text-xs text-slate-600"></div>
      </div>
    </section>
  </main>

  <footer class="border-t border-slate-200 bg-white mt-8">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 py-4 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2 text-xs text-slate-500">
      <span>daily-ai-info-hub · 自動化公開 AI 情報與研究雷達入口</span>
      <span>已通過隱私脫敏檢查（不含個人信箱、私人郵件連結或敏感紀錄）</span>
    </div>
  </footer>

  <div id="syncModal" class="hidden fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4">
    <div class="bg-white border border-slate-200 rounded-2xl max-w-lg w-full p-5 shadow-xl space-y-4">
      <div class="flex items-start justify-between gap-3 border-b border-slate-100 pb-3">
        <div>
          <h3 class="text-base font-bold text-slate-900">☁ 跨裝置同步（Private GitHub Gist）</h3>
          <p class="text-xs text-slate-500 mt-0.5">在手機與 Mac 同步「已讀／未讀狀態」與「所有收藏卡片」，憑證僅存於各裝置瀏覽器本機。</p>
        </div>
        <button type="button" id="btnCloseSyncModal" class="text-slate-400 hover:text-slate-700 text-lg leading-none px-1">✕</button>
      </div>
      <div class="bg-slate-50 border border-slate-200 rounded-lg p-3 text-xs text-slate-600 space-y-1.5">
        <div class="font-semibold text-slate-800">一次性設定步驟（請勿使用僅授權單一 Repo 的 Token，會回傳 403）：</div>
        <div>1. 點此建立 <a href="https://github.com/settings/tokens/new?scopes=gist&amp;description=daily-ai-info-hub-sync" target="_blank" rel="noopener noreferrer" class="text-sky-700 underline font-semibold">GitHub Classic Token（已自動勾選 gist 權限）↗</a> 並產生 Token（若改用 Fine-grained Token，須到最下方 <strong>Account permissions → Gists: Read and write</strong>，不要設在 Repository permissions）。</div>
        <div>2. 第一台裝置只需貼上 Token 後點擊「首次建立私人 Gist 並同步」，就會自動生成專屬 Secret Gist ID。</div>
        <div>3. 第二台裝置（例如手機）貼上同一組 Gist ID 與 Token 即可雙向自動同步。</div>
      </div>
      <div class="space-y-3 text-xs">
        <div>
          <label class="block font-semibold text-slate-700 mb-1">GitHub Token（須具 gist / Account→Gists 權限）</label>
          <input id="inputSyncToken" type="password" autocomplete="off" placeholder="貼上 ghp_...（Classic）或含 Account Gists 權限的 Token" class="w-full px-3 py-2 border border-slate-300 rounded-lg font-mono text-xs focus:outline-none focus:ring-2 focus:ring-slate-900" />
        </div>
        <div>
          <div class="flex items-center justify-between mb-1">
            <label class="font-semibold text-slate-700">Private Gist ID</label>
            <button type="button" id="btnCopyGistId" class="hidden text-[11px] font-semibold text-sky-700 hover:underline">複製 Gist ID</button>
          </div>
          <input id="inputSyncGistId" type="text" autocomplete="off" placeholder="首次設定可留空，點下方「自動建立」；第二台裝置請貼上" class="w-full px-3 py-2 border border-slate-300 rounded-lg font-mono text-xs focus:outline-none focus:ring-2 focus:ring-slate-900" />
        </div>
        <div id="syncDiagBox" class="hidden rounded-lg px-3 py-2 text-[11px] bg-slate-100 text-slate-700 border border-slate-200 font-mono break-all"></div>
        <div id="syncModalFeedback" class="hidden rounded-lg px-3 py-2 text-xs"></div>
      </div>
      <div class="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-slate-100">
        <button type="button" id="btnClearSync" class="px-3 py-1.5 rounded-lg text-xs font-semibold text-rose-700 hover:bg-rose-50 border border-rose-200">清除本機設定</button>
        <div class="flex flex-wrap gap-2">
          <button type="button" id="btnCreateAndSync" class="px-3 py-1.5 rounded-lg text-xs font-semibold border border-slate-300 bg-white text-slate-800 hover:bg-slate-50">首次建立私人 Gist 並同步</button>
          <button type="button" id="btnSaveAndSync" class="px-3.5 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 text-white hover:bg-slate-800">儲存並立即同步</button>
        </div>
      </div>
    </div>
  </div>

  <script>
    const PORTAL_RUNS = __PORTAL_RUNS_JSON__;
    const ALL_BOOKMARK_KEYS = PORTAL_RUNS.map(r => r.bookmark_key).filter(Boolean);
__GIST_SYNC_JS__
    const WEEKLY_DIGESTS = __WEEKLY_DIGESTS_JSON__;
    const MONTHLY_AUDITS = __MONTHLY_AUDITS_JSON__;
    const SYSTEM_HEALTH = __SYSTEM_HEALTH_JSON__;

    function escapeHtml(str) {
      return String(str ?? "").replace(/[&<>"']/g, ch => ({
        "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
      }[ch]));
    }

    function renderSystemHealth() {
      const pill = document.getElementById("badgeHealthPill");
      const oauth = SYSTEM_HEALTH.oauth || {};
      const privacyOk = SYSTEM_HEALTH.privacy_passed !== false;
      const ageText = typeof oauth.age_days === "number" ? `OAuth 已用 ${oauth.age_days}d` : "OAuth 未設定";
      pill.textContent = `${ageText} · 隱私稽核 ${privacyOk ? "PASS" : "FAIL"}`;

      const alerts = Array.isArray(SYSTEM_HEALTH.alerts) ? SYSTEM_HEALTH.alerts : [];
      const container = document.getElementById("hubAlertsContainer");
      if (!alerts.length) {
        container.classList.add("hidden");
        return;
      }
      const hasError = alerts.some(a => a.level === "error");
      container.className = hasError
        ? "bg-rose-50 border-b border-rose-200"
        : "bg-amber-50 border-b border-amber-200";
      container.innerHTML = `
        <div class="max-w-7xl mx-auto px-4 sm:px-6 py-2.5 space-y-1.5 text-xs ${hasError ? "text-rose-950" : "text-amber-950"}">
          ${alerts.map(a => `
            <div class="flex items-start gap-2">
              <span class="shrink-0 px-2 py-0.5 rounded font-semibold ${a.level === "error" ? "bg-rose-200 text-rose-950" : "bg-amber-200 text-amber-950"}">
                ${a.level === "error" ? "緊急提醒" : "系統提醒"}
              </span>
              <div>
                <strong>${escapeHtml(a.title)}</strong>：${escapeHtml(a.detail)}
              </div>
            </div>`).join("")}
        </div>`;
    }

    const ALL_ITEMS = [];
    for (const run of PORTAL_RUNS) {
      for (const b of run.briefing_items) {
        ALL_ITEMS.push({
          kind: "briefing",
          runDate: run.date,
          bookmarkKey: run.bookmark_key,
          id: b.id,
          title: b.title,
          category: b.category || "其他",
          badge: b.badge || "",
          source: b.source || "",
          date: b.date || run.date,
          url: b.url || "#",
          summary: b.summary || "",
          relevance: b.relevance || "",
          track: "",
          sourceOrigin: "",
          venueName: ""
        });
      }
      for (const r of run.radar_papers) {
        ALL_ITEMS.push({
          kind: "radar",
          runDate: run.date,
          bookmarkKey: run.bookmark_key,
          id: r.id,
          title: r.title,
          category: r.track === "core" ? "Track A · 個人研究相關" : "Track B · 整體 AI 趨勢",
          badge: r.status || "Preprint",
          source: r.venue || "",
          date: r.date || run.date,
          url: r.url || "#",
          summary: r.problem || "",
          relevance: r.alignment || "",
          method: r.method || "",
          results: r.results || "",
          limits: r.limits || "",
          tags: Array.isArray(r.tags) ? r.tags : [],
          track: r.track || "core",
          sourceOrigin: r.source_origin || "arXiv",
          venueName: r.venue_name || ""
        });
      }
    }

    function computePaperBreakdown(papers) {
      const origins = {};
      const venues = {};
      for (const p of papers) {
        const org = p.sourceOrigin || "Other";
        origins[org] = (origins[org] || 0) + 1;
        if (p.venueName) {
          venues[p.venueName] = (venues[p.venueName] || 0) + 1;
        }
      }
      return { origins, venues };
    }

    function readBookmarksForKey(storageKey) {
      try {
        const raw = localStorage.getItem(storageKey);
        return raw ? JSON.parse(raw) : {};
      } catch (e) {
        return {};
      }
    }

    function isItemSaved(item) {
      const map = readBookmarksForKey(item.bookmarkKey);
      if (map[item.id]) return true;
      for (const run of PORTAL_RUNS) {
        const m = readBookmarksForKey(run.bookmark_key);
        if (m[item.id]) return true;
      }
      return false;
    }

    function toggleSaveItem(item) {
      const map = readBookmarksForKey(item.bookmarkKey);
      const next = !isItemSaved(item);
      if (next) {
        map[item.id] = true;
      } else {
        delete map[item.id];
        for (const run of PORTAL_RUNS) {
          const m = readBookmarksForKey(run.bookmark_key);
          if (m[item.id]) {
            delete m[item.id];
            try { localStorage.setItem(run.bookmark_key, JSON.stringify(m)); } catch (e) {}
          }
        }
      }
      try { localStorage.setItem(item.bookmarkKey, JSON.stringify(map)); } catch (e) {}
      if (window.HubGistSync) {
        window.HubGistSync.recordBookmarkChange(item.bookmarkKey, item.id, next);
        window.HubGistSync.schedulePush(ALL_BOOKMARK_KEYS);
      }
      refreshBookmarkCounts();
      renderSavedHub();
      renderGlobalSearch();
    }

    function getSavedItems() {
      const seen = new Set();
      const saved = [];
      for (const item of ALL_ITEMS) {
        const dedupKey = `${item.runDate}::${item.kind}::${item.id}`;
        if (seen.has(dedupKey)) continue;
        if (isItemSaved(item)) {
          seen.add(dedupKey);
          saved.push(item);
        }
      }
      return saved;
    }

    const portalState = {
      activeTab: "archive",
      selectedDate: PORTAL_RUNS.length ? PORTAL_RUNS[0].date : "",
      chartsRendered: false,
      expandedPapers: {}
    };

    function refreshBookmarkCounts() {
      const count = getSavedItems().length;
      document.getElementById("kpiTotalSaved").textContent = String(count);
      document.getElementById("tabSavedCount").textContent = String(count);
    }

    function switchTab(tabName) {
      portalState.activeTab = tabName;
      document.querySelectorAll("main > section").forEach(sec => sec.classList.add("hidden"));
      document.getElementById("tab-" + tabName).classList.remove("hidden");
      document.querySelectorAll(".tab-btn").forEach(btn => {
        btn.className = btn.dataset.tab === tabName
          ? "tab-btn tab-btn-active px-3.5 py-2 rounded-lg text-xs sm:text-sm font-semibold transition"
          : "tab-btn tab-btn-idle px-3.5 py-2 rounded-lg text-xs sm:text-sm font-semibold transition border border-slate-200";
      });
      refreshBookmarkCounts();
      if (tabName === "weekly") renderWeeklySection();
      if (tabName === "saved") renderSavedHub();
      if (tabName === "search") renderGlobalSearch();
      if (tabName === "trends" && !portalState.chartsRendered) {
        renderPortalCharts();
        portalState.chartsRendered = true;
      }
    }

    function selectArchiveDate(dateStr) {
      portalState.selectedDate = dateStr;
      const run = PORTAL_RUNS.find(r => r.date === dateStr);
      if (!run) return;
      document.getElementById("viewerTitle").textContent = `${run.date} (${run.weekday}) · 覆蓋率 ${run.coverage_rate} · ${run.briefing_count} 則情報 / ${run.radar_count} 篇論文`;
      document.getElementById("btnViewerExternal").href = run.path;
      const frame = document.getElementById("dailyViewerFrame");
      if (window.innerWidth >= 1024 && frame.getAttribute("src") !== run.path) {
        frame.setAttribute("src", run.path);
      }
      renderArchiveList();
    }

    const READ_DATES_KEY = "daily_ai_info_hub_read_dates_v1";

    function readReadDates() {
      try {
        const raw = localStorage.getItem(READ_DATES_KEY);
        return raw ? JSON.parse(raw) : {};
      } catch (e) {
        return {};
      }
    }

    function markDateRead(dateStr, isRead = true) {
      if (!dateStr) return;
      if (window.HubGistSync) {
        window.HubGistSync.recordReadChange(dateStr, isRead);
        window.HubGistSync.schedulePush(ALL_BOOKMARK_KEYS);
        return;
      }
      const map = readReadDates();
      if (isRead) map[dateStr] = true;
      else delete map[dateStr];
      try { localStorage.setItem(READ_DATES_KEY, JSON.stringify(map)); } catch (e) {}
    }

    function renderArchiveList() {
      const q = document.getElementById("archiveDateSearch").value.trim().toLowerCase();
      const readMap = readReadDates();
      const filtered = PORTAL_RUNS.filter(r => !q || (r.date + " " + r.weekday + " " + r.summary_snippet).toLowerCase().includes(q));
      document.getElementById("archiveDateList").innerHTML = filtered.length ? filtered.map(r => {
        const active = r.date === portalState.selectedDate;
        const isRead = !!readMap[r.date];
        const okRate = r.failed === 0;
        const topVenueCount = (r.radar_papers || []).filter(p => p.source_origin === "Top Venue").length;
        const cardSurface = isRead
          ? "bg-slate-100 hover:bg-slate-200/70 text-slate-500 border-slate-200"
          : "bg-white hover:bg-slate-50 text-slate-900 border-slate-200 shadow-sm";
        const desktopActive = active ? "lg:bg-slate-900 lg:text-white lg:border-slate-900 lg:shadow-sm" : "";
        const badgeTone = okRate
          ? "bg-emerald-50 text-emerald-700 border border-emerald-200"
          : "bg-amber-50 text-amber-800 border border-amber-200";
        const badgeActive = active ? "lg:bg-white/15 lg:text-white lg:border-0" : "";
        const dotCls = isRead
          ? "bg-slate-300/80 hover:bg-slate-400"
          : "bg-sky-500 ring-2 ring-sky-100 hover:bg-sky-600";
        return `
          <button type="button" data-run-date="${escapeHtml(r.date)}" data-run-path="${escapeHtml(r.path)}"
            class="run-select-btn relative w-full text-left p-3.5 lg:p-3 rounded-xl border transition ${cardSurface} ${desktopActive}">
            <span role="button" tabindex="0" data-toggle-read="${escapeHtml(r.date)}" title="${isRead ? "標記為未讀" : "標記為已讀"}"
              class="read-toggle-dot absolute top-2 right-2 w-2.5 h-2.5 rounded-full transition ${dotCls}"></span>
            <div class="flex items-center justify-between gap-2 mb-1 pr-4">
              <span class="font-bold text-sm ${isRead && !active ? "text-slate-600" : ""}">${escapeHtml(r.date)} <span class="text-xs font-normal opacity-75">${escapeHtml(r.weekday)}</span></span>
              <span class="px-2 py-0.5 rounded text-[11px] font-semibold ${badgeTone} ${badgeActive}">
                ${escapeHtml(r.coverage_rate)}
              </span>
            </div>
            <div class="text-[11px] ${active ? "text-slate-500 lg:text-slate-300" : "text-slate-500"} mb-1">
              情報 ${r.briefing_count} 筆 · 論文 ${r.radar_count} 篇${topVenueCount ? ` (含頂會 ${topVenueCount})` : ""}
            </div>
            <p class="text-[11px] line-clamp-2 ${active ? "text-slate-600 lg:text-slate-300" : (isRead ? "text-slate-500" : "text-slate-600")}">${escapeHtml(r.summary_snippet)}</p>
            <div class="lg:hidden mt-2 text-[11px] font-semibold ${isRead ? "text-slate-500" : "text-sky-700"}">點擊開啟當日完整日報 →</div>
          </button>`;
      }).join("") : '<div class="text-xs text-slate-500 text-center py-6">找不到符合的日期紀錄。</div>';
    }

    function renderWeeklySection() {
      const el = document.getElementById("weeklyContent");
      if (WEEKLY_DIGESTS.length && WEEKLY_DIGESTS[0].top_papers) {
        el.innerHTML = WEEKLY_DIGESTS.map(w => `
          <div class="bg-white border border-slate-200 rounded-xl p-5 shadow-sm space-y-4">
            <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-100 pb-3">
              <div>
                <h3 class="text-base font-bold text-slate-900">${escapeHtml(w.title || w.week_id)}</h3>
                <p class="text-xs text-slate-500">${escapeHtml(w.window || "")}</p>
              </div>
              ${w.md_path ? `<a href="${escapeHtml(w.md_path)}" target="_blank" rel="noopener noreferrer" class="text-xs font-semibold text-sky-700 underline">開啟完整週報 Markdown ↗</a>` : ""}
            </div>
            ${w.source_breakdown ? `
              <div class="flex flex-wrap gap-2 text-[11px]">
                ${Object.entries(w.source_breakdown).map(([k, v]) => `<span class="px-2.5 py-1 rounded-md bg-slate-100 text-slate-800 font-semibold">${escapeHtml(k)}: ${v}</span>`).join("")}
                ${Object.entries(w.venue_breakdown || {}).map(([k, v]) => `<span class="px-2.5 py-1 rounded-md bg-indigo-50 text-indigo-800 border border-indigo-200 font-semibold">${escapeHtml(k)}: ${v}</span>`).join("")}
              </div>` : ""}
            ${Array.isArray(w.meta_trends) ? `
              <div>
                <h4 class="text-xs font-bold text-slate-800 uppercase tracking-wider mb-2">本週核心趨勢結論</h4>
                <ul class="list-disc pl-5 space-y-1.5 text-xs text-slate-700">
                  ${w.meta_trends.map(t => `<li>${escapeHtml(t)}</li>`).join("")}
                </ul>
              </div>` : ""}
            <div>
              <h4 class="text-xs font-bold text-slate-800 uppercase tracking-wider mb-2">本週 Top 精讀論文與情報</h4>
              <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
                ${w.top_papers.map(p => `
                  <div class="p-3 rounded-lg bg-slate-50 border border-slate-200 space-y-1">
                    <div class="text-[11px] font-semibold text-emerald-700">${escapeHtml(p.signal || "Track A")}</div>
                    <a href="${escapeHtml(p.url)}" target="_blank" rel="noopener noreferrer" class="text-xs font-bold text-slate-900 hover:text-sky-700 hover:underline block">${escapeHtml(p.title)}</a>
                    <p class="text-[11px] text-slate-600">${escapeHtml(p.reason || "")}</p>
                  </div>`).join("")}
              </div>
            </div>
          </div>`).join("");
        return;
      }

      const recentRuns = PORTAL_RUNS.slice(0, 7);
      const recentPapers = ALL_ITEMS.filter(i => i.kind === "radar");
      const { origins, venues } = computePaperBreakdown(recentPapers);
      const topVenuePapers = recentPapers.filter(p => p.sourceOrigin === "Top Venue");
      const trackAPapers = recentPapers.filter(p => p.track === "core" && p.sourceOrigin !== "Top Venue").slice(0, 6);
      const trackBPapers = recentPapers.filter(p => p.track === "trend").slice(0, 4);

      el.innerHTML = `
        <div class="bg-white border border-slate-200 rounded-xl p-5 shadow-sm space-y-4">
          <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-100 pb-3">
            <div>
              <h3 class="text-sm font-bold text-slate-900">Rolling 7-Day 精華與來源組成預覽（${escapeHtml(recentRuns[recentRuns.length - 1]?.date || "")} → ${escapeHtml(recentRuns[0]?.date || "")}）</h3>
              <p class="text-xs text-slate-500">正式週報將於週日 08:20 CST 自動寫入 runs/weekly-YYYY-Www/；以下為目前近 ${recentRuns.length} 日來源統計與研究焦點。</p>
            </div>
            <span class="px-2.5 py-0.5 rounded bg-slate-100 text-slate-700 text-[11px] font-semibold">Track A ${recentPapers.filter(i => i.track === "core").length} 篇 / Track B ${recentPapers.filter(i => i.track === "trend").length} 篇</span>
          </div>

          <div class="bg-slate-50 border border-slate-200 rounded-lg p-3 space-y-2">
            <div class="text-xs font-bold text-slate-800">論文來源與 Top Venue 組成統計（共 ${recentPapers.length} 篇）</div>
            <div class="flex flex-wrap gap-2 text-[11px]">
              ${Object.entries(origins).map(([k, v]) => `<span class="px-2.5 py-1 rounded bg-white border border-slate-300 font-semibold text-slate-800">${escapeHtml(k)}: ${v} 篇</span>`).join("")}
              ${Object.entries(venues).map(([k, v]) => `<span class="px-2.5 py-1 rounded bg-indigo-50 border border-indigo-200 font-semibold text-indigo-800">頂會 ${escapeHtml(k)}: ${v} 篇</span>`).join("")}
            </div>
          </div>

          ${topVenuePapers.length ? `
            <div class="space-y-2">
              <h4 class="text-xs font-bold text-indigo-800 uppercase tracking-wider">Top Venue (2026/2027) 頂會精選</h4>
              <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
                ${topVenuePapers.map(p => `
                  <div class="p-3 rounded-lg bg-indigo-50/40 border border-indigo-200/80 space-y-1">
                    <div class="flex items-center justify-between text-[11px] text-indigo-800 font-semibold">
                      <span>${escapeHtml(p.venueName || p.source)} · ${escapeHtml(p.badge)}</span>
                      <span class="text-slate-500 font-normal">${escapeHtml(p.runDate)}</span>
                    </div>
                    <a href="${escapeHtml(p.url)}" target="_blank" rel="noopener noreferrer" class="text-xs font-bold text-slate-900 hover:text-sky-700 hover:underline block">${escapeHtml(p.title)}</a>
                    <p class="text-[11px] text-slate-600">${escapeHtml(p.relevance || p.summary)}</p>
                  </div>`).join("")}
              </div>
            </div>` : ""}

          <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
            <div class="space-y-2.5">
              <h4 class="text-xs font-bold text-emerald-800 uppercase tracking-wider">Track A · 最新 Preprints 精選</h4>
              ${trackAPapers.map(p => `
                <div class="p-3 rounded-lg bg-emerald-50/40 border border-emerald-200/80 space-y-1">
                  <div class="flex items-center justify-between text-[11px] text-slate-500">
                    <span>${escapeHtml(p.sourceOrigin)} · ${escapeHtml(p.source)}</span>
                    <span>${escapeHtml(p.runDate)}</span>
                  </div>
                  <a href="${escapeHtml(p.url)}" target="_blank" rel="noopener noreferrer" class="text-xs font-bold text-slate-900 hover:text-sky-700 hover:underline block">${escapeHtml(p.title)}</a>
                  <p class="text-[11px] text-slate-600">${escapeHtml(p.relevance || p.summary)}</p>
                </div>`).join("")}
            </div>
            <div class="space-y-2.5">
              <h4 class="text-xs font-bold text-purple-800 uppercase tracking-wider">Track B · 整體 AI 趨勢與工程焦點</h4>
              ${trackBPapers.map(p => `
                <div class="p-3 rounded-lg bg-purple-50/40 border border-purple-200/80 space-y-1">
                  <div class="flex items-center justify-between text-[11px] text-slate-500">
                    <span>${escapeHtml(p.sourceOrigin)} · ${escapeHtml(p.source)}</span>
                    <span>${escapeHtml(p.runDate)}</span>
                  </div>
                  <a href="${escapeHtml(p.url)}" target="_blank" rel="noopener noreferrer" class="text-xs font-bold text-slate-900 hover:text-sky-700 hover:underline block">${escapeHtml(p.title)}</a>
                  <p class="text-[11px] text-slate-600">${escapeHtml(p.relevance || p.summary)}</p>
                </div>`).join("")}
            </div>
          </div>
        </div>`;
    }

    function renderItemCard(item, idxKey) {
      const saved = isItemSaved(item);
      if (item.kind === "radar") {
        const open = !!portalState.expandedPapers[`${item.runDate}::${item.id}`];
        const expandKey = `${item.runDate}::${item.id}`;
        return `
          <article class="col-span-full bg-white border border-slate-200 rounded-xl p-4 sm:p-5 shadow-sm">
            <div class="flex flex-col sm:flex-row sm:items-start sm:justify-between gap-2">
              <div>
                <div class="flex flex-wrap items-center gap-1.5 mb-1.5">
                  <span class="px-2 py-0.5 rounded text-[11px] font-semibold ${item.track === 'core' ? 'bg-emerald-50 text-emerald-700 border border-emerald-200' : 'bg-purple-50 text-purple-700 border border-purple-200'}">${item.track === 'core' ? '個人研究相關' : '整體 AI 趨勢'}</span>
                  <span class="px-2 py-0.5 rounded text-[11px] font-semibold ${item.sourceOrigin === 'Top Venue' ? 'bg-indigo-50 text-indigo-700 border border-indigo-200' : 'bg-sky-50 text-sky-700 border border-sky-200'}">${escapeHtml(item.venueName || item.sourceOrigin || item.badge)}</span>
                  <span class="px-2 py-0.5 rounded text-[11px] font-semibold bg-slate-100 text-slate-700">${escapeHtml(item.badge)}</span>
                  <span class="px-2 py-0.5 rounded text-[11px] font-medium bg-slate-50 text-slate-600 border border-slate-200">${escapeHtml(item.source)} · ${escapeHtml(item.date)}</span>
                  ${(item.tags || []).map(t => `<span class="px-2 py-0.5 rounded text-[11px] bg-slate-50 text-slate-700 border border-slate-200">${escapeHtml(t)}</span>`).join("")}
                  <a href="runs/${escapeHtml(item.runDate)}/daily_ai_info_hub.html" target="_blank" rel="noopener noreferrer" class="px-2 py-0.5 rounded text-[11px] bg-slate-50 text-sky-700 border border-slate-200 hover:underline">${escapeHtml(item.runDate)} 日報 ↗</a>
                </div>
                <h3 class="text-sm sm:text-base font-bold text-slate-900">
                  <a href="${escapeHtml(item.url)}" target="_blank" rel="noopener noreferrer" class="hover:text-sky-700 hover:underline">${escapeHtml(item.title)}</a>
                </h3>
              </div>
              <div class="flex items-center gap-2 shrink-0">
                <button type="button" data-item-idx="${idxKey}" class="portal-save-btn px-2.5 py-1.5 rounded-lg text-xs border ${saved ? 'bg-amber-50 border-amber-300 text-amber-800 font-semibold' : 'bg-white border-slate-300 text-slate-600 hover:bg-slate-50'}">
                  ${saved ? "★ 已收藏" : "☆ 收藏"}
                </button>
                <button type="button" data-expand-key="${escapeHtml(expandKey)}" class="portal-expand-btn px-3 py-1.5 rounded-lg text-xs font-semibold border border-slate-300 bg-white text-slate-700 hover:bg-slate-50">
                  ${open ? "收合細節 ▲" : "展開方法與限制 ▼"}
                </button>
              </div>
            </div>
            <p class="text-xs text-slate-600 mt-2"><strong class="text-slate-800">核心問題：</strong>${escapeHtml(item.summary)}</p>
            <div class="${open ? "mt-3 pt-3 border-t border-slate-100 grid grid-cols-1 md:grid-cols-2 gap-3 text-xs text-slate-700" : "hidden"}">
              <div><strong class="text-slate-900">方法：</strong>${escapeHtml(item.method || "")}</div>
              <div><strong class="text-slate-900">結果：</strong>${escapeHtml(item.results || "")}</div>
              <div><strong class="text-slate-900">限制：</strong>${escapeHtml(item.limits || "")}</div>
              <div><strong class="text-slate-900">研究關聯：</strong>${escapeHtml(item.relevance || "")}</div>
            </div>
          </article>`;
      }
      return `
        <article class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm flex flex-col justify-between gap-3">
          <div>
            <div class="flex items-start justify-between gap-2 mb-2">
              <div class="flex flex-wrap gap-1.5">
                <span class="px-2 py-0.5 rounded text-[11px] font-semibold bg-slate-100 text-slate-800">${escapeHtml(item.category)}</span>
                ${item.badge ? `<span class="px-2 py-0.5 rounded text-[11px] font-medium bg-sky-50 text-sky-700 border border-sky-100">${escapeHtml(item.badge)}</span>` : ""}
              </div>
              <button type="button" data-item-idx="${idxKey}" class="portal-save-btn shrink-0 text-xs px-2 py-1 rounded border ${saved ? "bg-amber-50 border-amber-300 text-amber-800 font-semibold" : "bg-white border-slate-200 text-slate-500 hover:bg-slate-50"}">
                ${saved ? "★ 已收藏" : "☆ 收藏"}
              </button>
            </div>
            <h3 class="text-sm sm:text-base font-bold text-slate-900 leading-snug mb-1.5">
              <a href="${escapeHtml(item.url)}" target="_blank" rel="noopener noreferrer" class="hover:text-sky-700 hover:underline">${escapeHtml(item.title)}</a>
            </h3>
            <p class="text-xs text-slate-600 leading-relaxed mb-2">${escapeHtml(item.summary)}</p>
            ${item.relevance ? `<div class="text-xs text-slate-700 bg-slate-50 border border-slate-100 rounded-lg p-2"><span class="font-semibold text-slate-900">研究關聯：</span>${escapeHtml(item.relevance)}</div>` : ""}
          </div>
          <div class="flex items-center justify-between text-[11px] text-slate-500 pt-2 border-t border-slate-100">
            <span>${escapeHtml(item.source)} · ${escapeHtml(item.date)}</span>
            <div class="flex items-center gap-3">
              <a href="runs/${escapeHtml(item.runDate)}/daily_ai_info_hub.html" target="_blank" rel="noopener noreferrer" class="text-slate-600 hover:underline">${escapeHtml(item.runDate)} 日報</a>
              <a href="${escapeHtml(item.url)}" target="_blank" rel="noopener noreferrer" class="font-semibold text-sky-700 hover:underline">原始連結 ↗</a>
            </div>
          </div>
        </article>`;
    }

    function renderSavedHub() {
      const saved = getSavedItems();
      const catSel = document.getElementById("savedCategoryFilter");
      const currentCat = catSel.value;
      const cats = Array.from(new Set(saved.map(i => i.category)));
      catSel.innerHTML = `<option value="all">全部類別 (${saved.length})</option>` +
        cats.map(c => `<option value="${escapeHtml(c)}" ${c === currentCat ? "selected" : ""}>${escapeHtml(c)}</option>`).join("");

      const q = document.getElementById("savedSearchInput").value.trim().toLowerCase();
      const catFilter = catSel.value;
      const filtered = saved.filter(item => {
        if (catFilter !== "all" && item.category !== catFilter) return false;
        if (q && !(item.title + " " + item.summary + " " + item.source + " " + item.relevance).toLowerCase().includes(q)) return false;
        return true;
      });
      document.getElementById("savedMatchCount").textContent = String(filtered.length);
      document.getElementById("savedCards").innerHTML = filtered.length
        ? filtered.map(item => renderItemCard(item, ALL_ITEMS.indexOf(item))).join("")
        : '<div class="col-span-full bg-white border border-slate-200 rounded-xl p-10 text-center text-sm text-slate-500">目前尚未收藏任何項目。您可以切換到「每日儀表板回顧」或「跨日檢索與論文庫」點擊 ☆ 收藏！</div>';
    }

    function renderGlobalSearch() {
      const q = document.getElementById("globalSearchInput").value.trim().toLowerCase();
      const typeF = document.getElementById("globalTypeFilter").value;
      const trackF = document.getElementById("globalTrackFilter").value;
      const originF = document.getElementById("globalOriginFilter").value;
      const dateF = document.getElementById("globalDateFilter").value;
      const filtered = ALL_ITEMS.filter(item => {
        if (typeF !== "all" && item.kind !== typeF) return false;
        if (dateF !== "all" && item.runDate !== dateF) return false;
        if (originF !== "all" && item.sourceOrigin !== originF) return false;
        if (trackF !== "all") {
          if (trackF === "core" || trackF === "trend") {
            if (item.track !== trackF) return false;
          } else if (item.category !== trackF) {
            return false;
          }
        }
        if (q && !(item.title + " " + item.summary + " " + item.source + " " + item.venueName + " " + item.relevance + " " + (item.tags || []).join(" ")).toLowerCase().includes(q)) return false;
        return true;
      });
      document.getElementById("globalSearchCount").textContent = String(filtered.length);
      document.getElementById("globalSearchCards").innerHTML = filtered.length
        ? filtered.map(item => renderItemCard(item, ALL_ITEMS.indexOf(item))).join("")
        : '<div class="col-span-full bg-white border border-slate-200 rounded-xl p-10 text-center text-sm text-slate-500">沒有符合條件的歷史情報或論文。</div>';
    }

    function renderPortalCharts() {
      const asc = [...PORTAL_RUNS].reverse();
      new Chart(document.getElementById("chartPortalDaily"), {
        type: "bar",
        data: {
          labels: asc.map(r => `${r.date.slice(5)} (${r.weekday})`),
          datasets: [
            { label: "每日情報增量", data: asc.map(r => r.briefing_count), backgroundColor: "#0f172a", borderRadius: 4 },
            { label: "Research Radar 論文", data: asc.map(r => r.radar_count), backgroundColor: "#10b981", borderRadius: 4 }
          ]
        },
        options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { position: "bottom" } }, scales: { y: { beginAtZero: true } } }
      });

      const catCounts = {};
      for (const item of ALL_ITEMS) {
        if (item.kind === "briefing") {
          catCounts[item.category] = (catCounts[item.category] || 0) + 1;
        }
      }
      const labels = Object.keys(catCounts);
      new Chart(document.getElementById("chartPortalTopics"), {
        type: "doughnut",
        data: {
          labels: labels.map(l => `${l} (${catCounts[l]})`),
          datasets: [{
            data: labels.map(l => catCounts[l]),
            backgroundColor: ["#0f172a", "#0ea5e9", "#10b981", "#6366f1", "#f59e0b", "#f43f5e", "#64748b"],
            borderWidth: 1
          }]
        },
        options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { position: "bottom" } } }
      });

      const radarPapers = ALL_ITEMS.filter(i => i.kind === "radar");
      const { origins, venues } = computePaperBreakdown(radarPapers);
      const originLabels = Object.keys(origins);
      new Chart(document.getElementById("chartPaperOrigins"), {
        type: "doughnut",
        data: {
          labels: originLabels.map(k => `${k} (${origins[k]})`),
          datasets: [{
            data: originLabels.map(k => origins[k]),
            backgroundColor: ["#0ea5e9", "#f59e0b", "#8b5cf6", "#4f46e5", "#64748b"],
            borderWidth: 1
          }]
        },
        options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { position: "bottom" } } }
      });

      const venueLabels = Object.keys(venues);
      new Chart(document.getElementById("chartTopVenues"), {
        type: "bar",
        data: {
          labels: venueLabels.length ? venueLabels : ["尚無頂會論文"],
          datasets: [{
            label: "收錄篇數",
            data: venueLabels.length ? venueLabels.map(k => venues[k]) : [0],
            backgroundColor: "#4f46e5",
            borderRadius: 4
          }]
        },
        options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { position: "bottom" } }, scales: { y: { beginAtZero: true, ticks: { stepSize: 1 } } } }
      });
    }

    function renderMonthlyAudits() {
      const container = document.getElementById("monthlyAuditList");
      if (!MONTHLY_AUDITS.length) {
        container.innerHTML = '<div class="p-4 rounded-lg bg-slate-50 border border-slate-200 text-slate-600">尚未產生月度稽核報告；每月 28 號自動排程執行後，覆蓋率報告與《隱私與公開資料雙重檢查紀錄》將會自動列於此處。</div>';
        return;
      }
      container.innerHTML = MONTHLY_AUDITS.map(a => `
        <div class="p-3 rounded-lg bg-slate-50 border border-slate-200 flex flex-wrap items-center justify-between gap-2">
          <span class="font-semibold text-slate-900">${escapeHtml(a.name)}</span>
          <div class="flex flex-wrap gap-2">
            ${a.files.map(f => `<a href="${escapeHtml(f)}" target="_blank" rel="noopener noreferrer" class="text-sky-700 underline">${escapeHtml(f.split("/").pop())}</a>`).join("")}
          </div>
        </div>`).join("");
    }

    function downloadTextFile(filename, content, mime) {
      const blob = new Blob([content], { type: mime });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(a.href);
    }

    document.getElementById("kpiTotalDays").textContent = String(PORTAL_RUNS.length);
    document.getElementById("kpiTotalBriefing").textContent = String(PORTAL_RUNS.reduce((s, r) => s + r.briefing_count, 0));
    document.getElementById("kpiTotalRadar").textContent = String(PORTAL_RUNS.reduce((s, r) => s + r.radar_count, 0));
    const dateSel = document.getElementById("globalDateFilter");
    for (const r of PORTAL_RUNS) {
      const opt = document.createElement("option");
      opt.value = r.date;
      opt.textContent = `${r.date} (${r.weekday})`;
      dateSel.appendChild(opt);
    }

    document.querySelectorAll(".tab-btn").forEach(btn => btn.addEventListener("click", () => switchTab(btn.dataset.tab)));
    document.getElementById("archiveDateSearch").addEventListener("input", renderArchiveList);
    document.getElementById("archiveDateList").addEventListener("click", e => {
      const dot = e.target.closest(".read-toggle-dot");
      if (dot) {
        e.stopPropagation();
        const d = dot.dataset.toggleRead;
        const map = readReadDates();
        markDateRead(d, !map[d]);
        renderArchiveList();
        return;
      }
      const btn = e.target.closest(".run-select-btn");
      if (!btn) return;
      markDateRead(btn.dataset.runDate, true);
      if (window.innerWidth < 1024 && btn.dataset.runPath) {
        window.location.href = btn.dataset.runPath;
        return;
      }
      selectArchiveDate(btn.dataset.runDate);
    });
    document.getElementById("btnOpenLatestTab").addEventListener("click", () => {
      if (PORTAL_RUNS.length) {
        markDateRead(PORTAL_RUNS[0].date, true);
        renderArchiveList();
      }
    });
    document.getElementById("btnViewerExternal").addEventListener("click", () => {
      if (portalState.selectedDate) {
        markDateRead(portalState.selectedDate, true);
        renderArchiveList();
      }
    });
    window.matchMedia("(min-width: 1024px)").addEventListener("change", e => {
      if (e.matches && portalState.selectedDate) selectArchiveDate(portalState.selectedDate);
    });
    document.getElementById("btnSyncBookmarks").addEventListener("click", () => {
      refreshBookmarkCounts();
      if (portalState.activeTab === "saved") renderSavedHub();
    });
    window.addEventListener("storage", () => {
      refreshBookmarkCounts();
      if (portalState.activeTab === "saved") renderSavedHub();
    });

    document.addEventListener("click", e => {
      const saveBtn = e.target.closest(".portal-save-btn");
      if (saveBtn) {
        const item = ALL_ITEMS[Number(saveBtn.dataset.itemIdx)];
        if (item) toggleSaveItem(item);
        return;
      }
      const expBtn = e.target.closest(".portal-expand-btn");
      if (expBtn) {
        const key = expBtn.dataset.expandKey;
        portalState.expandedPapers[key] = !portalState.expandedPapers[key];
        if (portalState.activeTab === "saved") renderSavedHub();
        if (portalState.activeTab === "search") renderGlobalSearch();
      }
    });

    document.getElementById("savedCategoryFilter").addEventListener("change", renderSavedHub);
    document.getElementById("savedSearchInput").addEventListener("input", renderSavedHub);
    document.getElementById("globalSearchInput").addEventListener("input", renderGlobalSearch);
    document.getElementById("globalTypeFilter").addEventListener("change", renderGlobalSearch);
    document.getElementById("globalTrackFilter").addEventListener("change", renderGlobalSearch);
    document.getElementById("globalOriginFilter").addEventListener("change", renderGlobalSearch);
    document.getElementById("globalDateFilter").addEventListener("change", renderGlobalSearch);

    document.getElementById("btnExportSavedJson").addEventListener("click", () => {
      const payload = {
        exported_at: new Date().toISOString(),
        read_dates: readReadDates(),
        items: getSavedItems().map(i => ({ runDate: i.runDate, kind: i.kind, id: i.id, bookmarkKey: i.bookmarkKey, title: i.title, url: i.url }))
      };
      downloadTextFile(`daily-ai-info-hub-bookmarks-${new Date().toISOString().slice(0, 10)}.json`, JSON.stringify(payload, null, 2), "application/json");
    });

    document.getElementById("btnExportSavedMd").addEventListener("click", () => {
      const saved = getSavedItems();
      const lines = ["# daily-ai-info-hub 收藏彙整", ""];
      for (const i of saved) {
        lines.push(`- **[${i.title}](${i.url})** (${i.runDate} · ${i.category})`);
        if (i.summary) lines.push(`  - 摘要：${i.summary}`);
        if (i.relevance) lines.push(`  - 研究關聯：${i.relevance}`);
      }
      downloadTextFile(`daily-ai-info-hub-bookmarks-${new Date().toISOString().slice(0, 10)}.md`, lines.join("\n"), "text/markdown");
    });

    document.getElementById("inputImportSavedJson").addEventListener("change", async e => {
      const file = e.target.files && e.target.files[0];
      if (!file) return;
      try {
        const parsed = JSON.parse(await file.text());
        if (parsed.read_dates && typeof parsed.read_dates === "object") {
          for (const [d, v] of Object.entries(parsed.read_dates)) {
            if (v) markDateRead(d, true);
          }
        }
        const items = Array.isArray(parsed.items) ? parsed.items : [];
        for (const it of items) {
          if (it.bookmarkKey && it.id) {
            const m = readBookmarksForKey(it.bookmarkKey);
            m[it.id] = true;
            localStorage.setItem(it.bookmarkKey, JSON.stringify(m));
            if (window.HubGistSync) window.HubGistSync.recordBookmarkChange(it.bookmarkKey, it.id, true);
          }
        }
        if (window.HubGistSync) window.HubGistSync.schedulePush(ALL_BOOKMARK_KEYS);
        renderArchiveList();
        refreshBookmarkCounts();
        renderSavedHub();
      } catch (err) {
        alert("JSON 格式無效，匯入失敗。");
      }
      e.target.value = "";
    });

    function showSyncFeedback(msg, isError = false) {
      const fb = document.getElementById("syncModalFeedback");
      fb.textContent = msg;
      fb.className = "rounded-lg px-3 py-2 text-xs " + (isError ? "bg-rose-50 text-rose-800 border border-rose-200" : "bg-emerald-50 text-emerald-800 border border-emerald-200");
      fb.classList.remove("hidden");
    }

    function updateSyncDiagBox() {
      const box = document.getElementById("syncDiagBox");
      if (!box) return;
      const cfg = window.HubGistSync.getConfig();
      if (!cfg.gistId || !cfg.token) {
        box.classList.add("hidden");
        return;
      }
      const rc = typeof cfg.lastReadCount === "number" ? cfg.lastReadCount : "—";
      const bc = typeof cfg.lastBookmarkCount === "number" ? cfg.lastBookmarkCount : "—";
      const ts = cfg.lastSyncAt ? new Date(cfg.lastSyncAt).toLocaleString() : "尚未同步";
      box.textContent = `Gist: ${cfg.gistId} | 雲端已讀: ${rc} 天 · 收藏: ${bc} 筆 | 最後同步: ${ts}`;
      box.classList.remove("hidden");
    }

    function updateSyncBadge(ev) {
      const cfg = (ev && ev.config) || window.HubGistSync.getConfig();
      const btn = document.getElementById("btnOpenSyncModal");
      const dot = document.getElementById("syncStatusDot");
      const label = document.getElementById("syncStatusLabel");
      updateSyncDiagBox();
      if (!cfg.token || !cfg.gistId) {
        btn.className = "inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-white text-slate-700 hover:bg-slate-100 border border-slate-200 transition";
        btn.title = "點擊設定 Private GitHub Gist 跨裝置同步";
        dot.className = "w-2 h-2 rounded-full bg-slate-300";
        label.textContent = "☁ 跨裝置同步";
        return;
      }
      if (ev && ev.status === "syncing") {
        btn.className = "inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-sky-50 text-sky-800 border border-sky-200 transition";
        dot.className = "w-2 h-2 rounded-full bg-sky-500 animate-pulse";
        label.textContent = "☁ 同步中...";
        return;
      }
      if (cfg.lastError) {
        btn.className = "inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-rose-50 text-rose-800 border border-rose-200 transition";
        btn.title = cfg.lastError;
        dot.className = "w-2 h-2 rounded-full bg-rose-500";
        label.textContent = "☁ 同步異常（點此查看）";
        return;
      }
      btn.className = "inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-white text-slate-700 hover:bg-slate-100 border border-slate-200 transition";
      btn.title = `Gist ID: ${cfg.gistId}`;
      dot.className = "w-2 h-2 rounded-full bg-emerald-500";
      const tStr = cfg.lastSyncAt ? new Date(cfg.lastSyncAt).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }) : "";
      label.textContent = tStr ? `☁ 已同步 ${tStr}` : "☁ 已連線";
    }

    const syncModal = document.getElementById("syncModal");
    document.getElementById("btnOpenSyncModal").addEventListener("click", () => {
      const cfg = window.HubGistSync.getConfig();
      document.getElementById("inputSyncToken").value = cfg.token || "";
      document.getElementById("inputSyncGistId").value = cfg.gistId || "";
      document.getElementById("btnCopyGistId").classList.toggle("hidden", !cfg.gistId);
      if (cfg.lastError) showSyncFeedback(cfg.lastError, true);
      else document.getElementById("syncModalFeedback").classList.add("hidden");
      syncModal.classList.remove("hidden");
    });
    document.getElementById("btnCloseSyncModal").addEventListener("click", () => syncModal.classList.add("hidden"));
    syncModal.addEventListener("click", e => { if (e.target === syncModal) syncModal.classList.add("hidden"); });
    document.getElementById("btnCopyGistId").addEventListener("click", async () => {
      const id = document.getElementById("inputSyncGistId").value.trim();
      if (!id) return;
      try { await navigator.clipboard.writeText(id); showSyncFeedback("已複製 Gist ID：" + id); } catch (e) {}
    });
    document.getElementById("btnCreateAndSync").addEventListener("click", async () => {
      const token = document.getElementById("inputSyncToken").value.trim();
      if (!token) { showSyncFeedback("請先貼上 GitHub Token（僅需 Gists Read/Write 權限）。", true); return; }
      try {
        showSyncFeedback("正在建立 Private Gist 並上傳目前裝置狀態...");
        const gid = await window.HubGistSync.createPrivateGist(token, ALL_BOOKMARK_KEYS);
        document.getElementById("inputSyncGistId").value = gid;
        document.getElementById("btnCopyGistId").classList.remove("hidden");
        showSyncFeedback(`建立並同步成功！Gist ID：${gid}（第二台裝置請貼上此 ID 與同一組 Token）`);
      } catch (err) {
        showSyncFeedback(String(err && err.message ? err.message : err), true);
      }
    });
    document.getElementById("btnSaveAndSync").addEventListener("click", async () => {
      const token = document.getElementById("inputSyncToken").value.trim();
      const gistId = window.HubGistSync.extractGistId(document.getElementById("inputSyncGistId").value);
      if (!token || !gistId) { showSyncFeedback("請填寫 Token 與 Gist ID（首次設定請改按「首次建立私人 Gist 並同步」）。", true); return; }
      document.getElementById("inputSyncGistId").value = gistId;
      window.HubGistSync.saveConfig({ token, gistId, lastError: "" });
      const res = await window.HubGistSync.syncNow(ALL_BOOKMARK_KEYS);
      if (res.ok) {
        syncBookmarksLive();
        document.getElementById("btnCopyGistId").classList.remove("hidden");
        const c = res.counts || {};
        showSyncFeedback(`已完成雙向同步！目前雲端共有已讀 ${c.readCount ?? 0} 天、收藏 ${c.bookmarkCount ?? 0} 筆。`);
      } else {
        const cfg = window.HubGistSync.getConfig();
        showSyncFeedback(cfg.lastError || "同步失敗，請確認 Token 與 Gist ID。", true);
      }
    });
    document.getElementById("btnClearSync").addEventListener("click", () => {
      window.HubGistSync.clearConfig();
      document.getElementById("inputSyncToken").value = "";
      document.getElementById("inputSyncGistId").value = "";
      document.getElementById("btnCopyGistId").classList.add("hidden");
      showSyncFeedback("已清除此裝置的 Gist 同步設定（本地資料仍保留）。");
    });

    function syncBookmarksLive() {
      refreshBookmarkCounts();
      renderArchiveList();
      if (portalState.activeTab === "saved") renderSavedHub();
      if (portalState.activeTab === "search") renderGlobalSearch();
    }
    window.HubGistSync.subscribe(ev => {
      updateSyncBadge(ev);
      if (ev && ev.localChanged) syncBookmarksLive();
    });
    window.addEventListener("storage", syncBookmarksLive);
    window.addEventListener("focus", () => { syncBookmarksLive(); if (window.HubGistSync.isConfigured()) window.HubGistSync.syncNow(ALL_BOOKMARK_KEYS); });
    window.addEventListener("pageshow", () => { syncBookmarksLive(); if (window.HubGistSync.isConfigured()) window.HubGistSync.syncNow(ALL_BOOKMARK_KEYS); });
    document.addEventListener("visibilitychange", () => {
      if (document.visibilityState === "visible" && window.HubGistSync.isConfigured()) window.HubGistSync.syncNow(ALL_BOOKMARK_KEYS);
    });
    window.addEventListener("message", e => {
      if (e && e.data && e.data.type === "daily_ai_info_hub_bookmarks_updated") {
        syncBookmarksLive();
      }
    });

    renderSystemHealth();
    refreshBookmarkCounts();
    renderMonthlyAudits();
    updateSyncBadge();
    if (PORTAL_RUNS.length) selectArchiveDate(PORTAL_RUNS[0].date);
    if (window.HubGistSync.isConfigured()) window.HubGistSync.syncNow(ALL_BOOKMARK_KEYS);
  </script>
</body>
</html>
"""


def main() -> None:
    runs = collect_runs()
    weekly_digests = collect_weekly_digests()
    audits = collect_monthly_audits()
    health = load_system_alerts()
    latest_date = runs[0]["date"] if runs else "N/A"
    latest_path = runs[0]["path"] if runs else "#"

    runs_json = json.dumps(runs, ensure_ascii=False).replace("</", "<\\/")
    weekly_json = json.dumps(weekly_digests, ensure_ascii=False).replace("</", "<\\/")
    audits_json = json.dumps(audits, ensure_ascii=False).replace("</", "<\\/")
    health_json = json.dumps(health, ensure_ascii=False).replace("</", "<\\/")

    html = (
        HTML_TEMPLATE.replace("__LATEST_DATE__", latest_date)
        .replace("__LATEST_PATH__", latest_path)
        .replace("__PORTAL_RUNS_JSON__", runs_json)
        .replace("__WEEKLY_DIGESTS_JSON__", weekly_json)
        .replace("__MONTHLY_AUDITS_JSON__", audits_json)
        .replace("__SYSTEM_HEALTH_JSON__", health_json)
        .replace("__GIST_SYNC_JS__", GIST_SYNC_JS)
    )
    out = ROOT / "index.html"
    out.write_text(html, encoding="utf-8")
    print(f"Generated {out} ({len(runs)} runs, {len(weekly_digests)} weekly digests, alerts={len(health.get('alerts', []))})")


if __name__ == "__main__":
    main()
