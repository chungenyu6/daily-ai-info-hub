"""Deterministic HTML generator for daily-ai-info-hub daily dashboards."""
from __future__ import annotations

from datetime import datetime
from pathlib import Path
import argparse
import csv
import html
import json
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from gist_sync import GIST_SYNC_JS  # noqa: E402
WEEKDAYS_ZH = ["週一", "週二", "週三", "週四", "週五", "週六", "週日"]
PAPER_BADGES = {"preprint", "top venue paper", "peer-reviewed", "research core"}
PAPER_SOURCE_RE = re.compile(r"^(?:arXiv|alphaXiv|Hugging Face(?!\s+Blog)(?:\s+Papers)?|HF\s+(?:Daily\s+)?Papers|OpenReview|PMLR)\b", re.I)

CATEGORY_ORDER_MAP = {
    "Frontier Lab Research": 0,
    "AI Reliability / Eval / Safety": 1,
    "AI Reliability / Eval": 1,
    "AI Reliability / UQ / CUSP": 1,
    "AI Reliability / Falsification": 1,
    "UAV / Robotics（商用／搜救／自主）": 2,
    "UAV / Robotics": 2,
    "Robotics / Adaptive Routing": 2,
    "企業與產品": 3,
    "開發者與平台": 3,
    "Cloud / 基礎設施": 4,
    "產業財務 & 趨勢": 5,
    "產業財務": 5,
    "AI 趨勢": 5,
    "國防與徵案動態": 7,
    "UAV / Defense AI": 7,
    "Defense AI / ISR": 7,
    "即將截止提醒": 8,
    "即將截止機會": 8,
    "明日截止提醒": 8,
}


def category_rank(name: str) -> int:
    s = str(name or "").strip()
    if s in CATEGORY_ORDER_MAP:
        return CATEGORY_ORDER_MAP[s]
    low = s.lower()
    if "frontier lab" in low:
        return 0
    if "reliability" in low or "safety" in low or "eval" in low:
        return 1
    if "robot" in low or ("uav" in low and "defense" not in low and "國防" not in s):
        return 2
    if "國防" in s or "defense" in low:
        return 7
    if "截止" in s or "deadline" in low:
        return 8
    return 6


def load_sources_config() -> tuple[dict[str, str], list[str]]:
    cfg = json.loads((ROOT / "config/SOURCES.yaml").read_text(encoding="utf-8"))
    source_urls: dict[str, str] = cfg.get("source_urls", {})
    ordered: list[str] = []
    for acct in cfg.get("gmail", {}).get("accounts", []):
        name = acct.get("name", "").strip()
        if name and name not in ordered:
            ordered.append(name)
            if acct.get("url") and name not in source_urls:
                source_urls[name] = acct["url"]
    for group in (
        cfg.get("official", {}).get("sources", []),
        cfg.get("academic", {}).get("core", []),
        cfg.get("academic", {}).get("auxiliary", []),
    ):
        for s in group:
            if s not in ordered:
                ordered.append(s)
    return source_urls, ordered


def validate_no_paper_in_briefing(items: list[dict], date_str: str) -> None:
    bad = []
    for it in items:
        badge = str(it.get("badge", "")).strip().lower()
        source = str(it.get("source", "")).strip()
        url = str(it.get("url", "")).strip().lower()
        if (
            badge in PAPER_BADGES
            or PAPER_SOURCE_RE.search(source)
            or "arxiv.org/abs/" in url
            or "alphaxiv.org/abs/" in url
            or "huggingface.co/papers/" in url
            or "aclanthology.org/" in url
        ):
            bad.append(it.get("id") or it.get("title", "")[:40])
    if bad:
        raise ValueError(
            f"{date_str}: briefing_items must NOT contain preprints or academic papers (move to radar_papers): {bad}"
        )


def load_coverage_rows(run_dir: Path, source_urls: dict[str, str], ordered_sources: list[str], run_data: dict) -> tuple[list[dict], dict]:
    cov_path = run_dir / "coverage.csv"
    if cov_path.is_file():
        rows = []
        with cov_path.open(encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                src = r.get("source", "").strip()
                rows.append(
                    {
                        "source": src,
                        "url": r.get("url") or source_urls.get(src, ""),
                        "status": r.get("status", "not_queried").strip(),
                        "window": r.get("window", "").strip(),
                        "query": r.get("query", "").strip(),
                        "note": r.get("note", "").strip(),
                    }
                )
        counts = {
            "total": len(rows),
            "success_results": sum(1 for r in rows if r["status"] == "success_results"),
            "success_empty": sum(1 for r in rows if r["status"] == "success_empty"),
            "failed": sum(1 for r in rows if r["status"] == "failed"),
            "not_queried": sum(1 for r in rows if r["status"] == "not_queried"),
            "not_logged": 0,
            "queried": sum(1 for r in rows if r["status"] in {"success_results", "success_empty"}),
        }
        return rows, counts

    # Fallback when historical date (e.g. 2026-11-29) only archived summary counts without coverage.csv
    override = run_data.get("coverage_summary_override") or {}
    rows = [
        {
            "source": src,
            "url": source_urls.get(src, ""),
            "status": "not_logged",
            "window": "歷史彙總",
            "query": "當日僅保存圖表摘要，未逐筆匯出 coverage.csv",
            "note": "已由 SOURCES.yaml 補齊官方超連結供點擊驗證",
        }
        for src in ordered_sources
    ]
    sr = int(override.get("success_results", 0))
    se = int(override.get("success_empty", len(ordered_sources)))
    fl = int(override.get("failed", 0))
    total = int(override.get("total", len(ordered_sources)))
    counts = {
        "total": total,
        "success_results": sr,
        "success_empty": se,
        "failed": fl,
        "not_queried": 0,
        "not_logged": len(rows) if sr == 0 and fl == 0 else 0,
        "queried": sr + se,
        "failed_label": override.get("failed_label", f"failed ({fl})"),
    }
    return rows, counts


def collect_trend_series(target_date: str, current_queried: int, current_briefing: int, current_radar: int) -> list[dict]:
    dates: set[str] = {target_date}
    for d in ROOT.glob("runs/????-??-??"):
        if d.is_dir() and ((d / "run_data.json").is_file() or (d / "daily_ai_info_hub.html").is_file()):
            dates.add(d.name)
    series = []
    for d_str in sorted(dates)[-7:]:
        d_dir = ROOT / "runs" / d_str
        try:
            wd = WEEKDAYS_ZH[datetime.strptime(d_str, "%Y-%m-%d").weekday()]
            label = f"{d_str[5:]} ({wd})"
        except ValueError:
            label = d_str
        if d_str == target_date:
            series.append({"label": label, "queried": current_queried, "briefing": current_briefing, "radar": current_radar})
            continue
        rd_path = d_dir / "run_data.json"
        if rd_path.is_file():
            rd = json.loads(rd_path.read_text(encoding="utf-8"))
            cov_p = d_dir / "coverage.csv"
            if cov_p.is_file():
                crows = list(csv.DictReader(cov_p.open(encoding="utf-8")))
                q = sum(1 for r in crows if r["status"] in {"success_results", "success_empty"})
            else:
                ov = rd.get("coverage_summary_override") or {}
                q = int(ov.get("success_results", 0)) + int(ov.get("success_empty", 45))
            series.append(
                {
                    "label": label,
                    "queried": q,
                    "briefing": len(rd.get("briefing_items", [])),
                    "radar": len(rd.get("radar_papers", [])),
                }
            )
            continue
        # Fallback reading existing HTML when another date hasn't been converted yet
        html_p = d_dir / "daily_ai_info_hub.html"
        if html_p.is_file():
            txt = html_p.read_text(encoding="utf-8")
            m_b = re.search(r"const\s+BRIEFING_ITEMS\s*=\s*(\[[\s\S]*?\]);", txt)
            m_r = re.search(r"const\s+RADAR_PAPERS\s*=\s*(\[[\s\S]*?\]);", txt)
            b_cnt = len(json.loads(m_b.group(1))) if m_b and m_b.group(1).lstrip().startswith("[") else 0
            r_cnt = len(json.loads(m_r.group(1))) if m_r and m_r.group(1).lstrip().startswith("[") else 0
            cov_p = d_dir / "coverage.csv"
            q = 45
            if cov_p.is_file():
                crows = list(csv.DictReader(cov_p.open(encoding="utf-8")))
                q = sum(1 for r in crows if r["status"] in {"success_results", "success_empty"})
            series.append({"label": label, "queried": q, "briefing": b_cnt, "radar": r_cnt})
    return series


def build_html(date_str: str, allow_paper_overlap: bool = False) -> Path:
    run_dir = ROOT / "runs" / date_str
    data_path = run_dir / "run_data.json"
    if not data_path.is_file():
        raise FileNotFoundError(f"Missing {data_path}")

    run_data = json.loads(data_path.read_text(encoding="utf-8"))
    source_urls, ordered_sources = load_sources_config()

    briefing_items: list[dict] = sorted(
        run_data.get("briefing_items", []),
        key=lambda it: category_rank(str(it.get("category", ""))),
    )
    radar_papers: list[dict] = run_data.get("radar_papers", [])
    if not allow_paper_overlap:
        validate_no_paper_in_briefing(briefing_items, date_str)

    coverage_rows, cov_counts = load_coverage_rows(run_dir, source_urls, ordered_sources, run_data)
    trend_series = collect_trend_series(
        date_str, cov_counts["queried"], len(briefing_items), len(radar_papers)
    )

    version = run_data.get("version", "v1.5 (AOS v1.6)")
    cutoff = run_data.get("cutoff", f"{date_str} 08:00 CST")
    subtitle = run_data.get(
        "subtitle",
        "已排除既有重複與學術論文重複卡片，彙整個人 Gmail 電子報、防務與前沿 AI 官方動態，並於 Research Radar 獨立追蹤雙軌論文",
    )
    status_badge = run_data.get("status_badge", "狀態正常")
    status_tone = run_data.get("status_tone", "emerald")
    status_html = run_data.get(
        "status_html",
        f"<strong>Gmail personal</strong> 與官方／學術來源查詢完成（<code>{cov_counts['queried']}/{cov_counts['total']}</code>）；"
        "<strong>Venue Tracker</strong> 使用 <code>config/venues.json</code>（26 個頂會名單）。",
    )
    digest_html = run_data.get("digest_html", "")
    bookmark_key = run_data.get(
        "bookmark_storage_key", f"daily_ai_info_hub_bookmarks_{date_str.replace('-', '')}"
    )

    categories: list[str] = []
    for it in briefing_items:
        c = str(it.get("category", "")).strip()
        if c and c not in categories:
            categories.append(c)
    categories.sort(key=category_rank)

    radar_tags: list[str] = []
    for p in radar_papers:
        for t in p.get("tags", []):
            if t not in radar_tags:
                radar_tags.append(t)

    banner_cls = (
        "bg-amber-50 border-b border-amber-200 text-amber-900"
        if status_tone == "amber"
        else "bg-emerald-50 border-b border-emerald-200 text-emerald-900"
    )
    badge_cls = (
        "bg-amber-200 text-amber-950"
        if status_tone == "amber"
        else "bg-emerald-200 text-emerald-950"
    )

    chart_labels = [
        f"success_results ({cov_counts['success_results']})",
        f"success_empty ({cov_counts['success_empty']})",
        cov_counts.get("failed_label") or f"failed ({cov_counts['failed']})",
    ]
    chart_data = [
        cov_counts["success_results"],
        cov_counts["success_empty"],
        cov_counts["failed"],
    ]

    cat_buttons_html = "\n            ".join(
        f'<button type="button" data-cat="{html.escape(c, quote=True)}" '
        'class="cat-btn px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-100 text-slate-700 hover:bg-slate-200">'
        f"{html.escape(c)}</button>"
        for c in categories
    )
    radar_tag_options_html = "\n            ".join(
        f'<option value="{html.escape(t, quote=True)}">{html.escape(t)}</option>'
        for t in radar_tags
    )

    out_html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>daily-ai-info-hub {html.escape(version)} · {html.escape(date_str)} 每日增量儀表板</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Noto+Sans+TC:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <script src="https://cdn.tailwindcss.com/3.4.17"></script>
  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
  <style>
    body {{ font-family: 'Inter', 'Noto Sans TC', sans-serif; background: #f8fafc; color: #0f172a; }}
    .tab-btn-active {{ background: #0f172a; color: #ffffff; }}
    .tab-btn-idle {{ background: #ffffff; color: #475569; }}
    .tab-btn-idle:hover {{ background: #f1f5f9; color: #0f172a; }}
  </style>
</head>
<body class="min-h-screen flex flex-col">
  <header class="bg-slate-900 text-white border-b border-slate-800">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 py-5 flex flex-col gap-4 lg:flex-row lg:items-center lg:justify-between">
      <div>
        <div class="flex flex-wrap items-center gap-2 mb-1.5">
          <a href="../../index.html" class="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 transition">
            ← 返回總覽主頁
          </a>
          <span id="dailyGistStatus" class="hidden px-2.5 py-0.5 rounded-full text-xs font-medium bg-emerald-500/15 text-emerald-300 border border-emerald-500/30"></span>
          <span class="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
            {html.escape(version)} · Local &amp; GitHub Pages
          </span>
          <span class="px-2.5 py-0.5 rounded-full text-xs font-medium bg-sky-500/20 text-sky-300 border border-sky-500/30">
            {html.escape(date_str)} 每日增量 (Delta)
          </span>
          <span class="px-2.5 py-0.5 rounded-full text-xs font-medium bg-slate-800 text-slate-300 border border-slate-700">
            Cutoff: {html.escape(cutoff)}
          </span>
        </div>
        <h1 class="text-xl sm:text-2xl font-bold tracking-tight">daily-ai-info-hub 每日情報儀表板</h1>
        <p class="text-xs sm:text-sm text-slate-400 mt-0.5">{html.escape(subtitle)}</p>
      </div>
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-2.5 text-left">
        <div class="bg-slate-800/80 border border-slate-700 rounded-lg px-3 py-2">
          <div class="text-[11px] text-slate-400">來源查詢率</div>
          <div class="text-lg font-bold text-emerald-400">{cov_counts['queried']} / {cov_counts['total']}</div>
        </div>
        <div class="bg-slate-800/80 border border-slate-700 rounded-lg px-3 py-2">
          <div class="text-[11px] text-slate-400">今日非論文增量</div>
          <div class="text-lg font-bold text-white">{len(briefing_items)}</div>
        </div>
        <div class="bg-slate-800/80 border border-slate-700 rounded-lg px-3 py-2">
          <div class="text-[11px] text-slate-400">新增論文雷達</div>
          <div class="text-lg font-bold text-sky-400">{len(radar_papers)}</div>
        </div>
        <div class="bg-slate-800/80 border border-slate-700 rounded-lg px-3 py-2">
          <div class="text-[11px] text-slate-400">已收藏</div>
          <div class="text-lg font-bold text-amber-400" id="kpiSavedCount">0</div>
        </div>
      </div>
    </div>
  </header>

  <div class="{banner_cls}">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 py-2 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2 text-xs">
      <div class="flex items-start sm:items-center gap-2">
        <span class="shrink-0 px-2 py-0.5 rounded font-semibold {badge_cls}">{html.escape(status_badge)}</span>
        <span>{status_html}</span>
      </div>
    </div>
  </div>

  <nav class="bg-white border-b border-slate-200 sticky top-0 z-20">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 py-2.5 flex flex-wrap gap-2" role="tablist">
      <button type="button" data-tab="briefing" class="tab-btn tab-btn-active px-3.5 py-2 rounded-lg text-xs sm:text-sm font-semibold transition">
        今日增量總覽 ({len(briefing_items)})
      </button>
      <button type="button" data-tab="radar" class="tab-btn tab-btn-idle px-3.5 py-2 rounded-lg text-xs sm:text-sm font-semibold transition border border-slate-200">
        Research Radar 雙軌 ({len(radar_papers)})
      </button>
      <button type="button" data-tab="coverage" class="tab-btn tab-btn-idle px-3.5 py-2 rounded-lg text-xs sm:text-sm font-semibold transition border border-slate-200">
        來源覆蓋與跨日趨勢 ({len(coverage_rows)})
      </button>
    </div>
  </nav>

  <main class="max-w-7xl w-full mx-auto px-4 sm:px-6 py-6 flex-1">
    <section id="tab-briefing" class="space-y-5">
      <div class="bg-white border border-slate-200 rounded-xl p-4 sm:p-5 shadow-sm">
        <h2 class="text-sm font-bold text-slate-900 uppercase tracking-wider mb-2">今日核心增量（Daily Digest）· {html.escape(date_str)} Delta</h2>
        <p class="text-sm text-slate-700 leading-relaxed">{digest_html}</p>
      </div>

      <div class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm space-y-3">
        <div class="flex flex-col md:flex-row md:items-center md:justify-between gap-3">
          <div class="flex flex-wrap gap-1.5" id="categoryFilters">
            <button type="button" data-cat="all" class="cat-btn px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 text-white">全部</button>
            {cat_buttons_html}
          </div>
          <div class="flex items-center gap-2">
            <input id="briefingSearch" type="search" placeholder="搜尋關鍵字..." class="w-full md:w-56 px-3 py-1.5 text-xs border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-slate-900" />
            <button id="btnToggleSavedOnly" type="button" class="shrink-0 px-3 py-1.5 rounded-lg text-xs font-semibold border border-slate-300 bg-white text-slate-700 hover:bg-slate-100">僅看已收藏</button>
          </div>
        </div>
        <div class="text-xs text-slate-500">顯示 <span id="briefingMatchCount" class="font-semibold text-slate-800">0</span> 筆非論文情報增量（學術論文請見 Research Radar 分頁）</div>
      </div>

      <div id="briefingCards" class="grid grid-cols-1 md:grid-cols-2 gap-4"></div>
    </section>

    <section id="tab-radar" class="hidden space-y-5">
      <div class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
        <div>
          <h2 class="text-base font-bold text-slate-900">Research Radar · {html.escape(date_str)} 雙軌新增論文</h2>
          <p class="text-xs text-slate-500">集中呈現 Preprints 與 2026/2027 Top Venue 論文，支援雙軌篩選、領域標籤與個人收藏同步。</p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <div class="inline-flex rounded-lg border border-slate-300 bg-slate-50 p-0.5" id="radarTrackFilters">
            <button type="button" data-rtrack="all" class="rtrack-btn px-2.5 py-1 rounded-md text-xs font-semibold bg-slate-900 text-white">雙軌全部</button>
            <button type="button" data-rtrack="core" class="rtrack-btn px-2.5 py-1 rounded-md text-xs font-semibold text-slate-700 hover:bg-white">個人研究相關</button>
            <button type="button" data-rtrack="trend" class="rtrack-btn px-2.5 py-1 rounded-md text-xs font-semibold text-slate-700 hover:bg-white">整體 AI 趨勢</button>
          </div>
          <select id="radarTagFilter" class="px-2.5 py-1.5 text-xs border border-slate-300 rounded-lg bg-white text-slate-700">
            <option value="all">全部領域標籤</option>
            {radar_tag_options_html}
          </select>
          <button id="btnToggleRadarSavedOnly" type="button" class="shrink-0 px-3 py-1.5 rounded-lg text-xs font-semibold border border-slate-300 bg-white text-slate-700 hover:bg-slate-100">僅看已收藏</button>
        </div>
      </div>
      <div id="radarOriginStats" class="bg-white border border-slate-200 rounded-xl p-3.5 shadow-sm flex flex-wrap items-center gap-2 text-xs"></div>
      <div id="radarCards" class="space-y-4"></div>
    </section>

    <section id="tab-coverage" class="hidden space-y-5">
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <div class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm">
          <h3 class="text-sm font-bold text-slate-900 mb-3">{html.escape(date_str)} 來源查詢狀態 ({cov_counts['total']} 項)</h3>
          <div class="relative h-72"><canvas id="chartCoverageStatus"></canvas></div>
        </div>
        <div class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm">
          <h3 class="text-sm font-bold text-slate-900 mb-3">跨日情報與論文趨勢 ({len(trend_series)} 日)</h3>
          <div class="relative h-72"><canvas id="chartMultiDayTrend"></canvas></div>
        </div>
      </div>

      <div class="bg-white border border-slate-200 rounded-xl p-4 sm:p-5 shadow-sm space-y-3">
        <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
          <div>
            <h3 class="text-sm font-bold text-slate-900">完整來源覆蓋與超連結明細表 ({len(coverage_rows)} 項)</h3>
            <p class="text-xs text-slate-500">所有來源皆附帶 <code>config/SOURCES.yaml</code> 固定官方網址超連結，點擊即可開啟實際檢索頁面查核。</p>
          </div>
          <div class="flex flex-wrap gap-2">
            <select id="coverageStatusFilter" class="px-3 py-1.5 text-xs border border-slate-300 rounded-lg bg-white">
              <option value="all">全部狀態 ({len(coverage_rows)})</option>
              <option value="success_results">success_results ({cov_counts['success_results']})</option>
              <option value="success_empty">success_empty ({cov_counts['success_empty']})</option>
              <option value="failed">failed ({cov_counts['failed']})</option>
              {f'<option value="not_logged">not_logged ({cov_counts["not_logged"]})</option>' if cov_counts["not_logged"] else ''}
            </select>
            <input id="coverageSearch" type="search" placeholder="搜尋來源名稱或查詢詞..." class="px-3 py-1.5 text-xs border border-slate-300 rounded-lg" />
          </div>
        </div>
        <div class="overflow-x-auto">
          <table class="w-full text-left border-collapse text-xs">
            <thead>
              <tr class="border-b border-slate-200 text-slate-500 bg-slate-50">
                <th class="py-2 px-3 font-semibold">來源 (Source)</th>
                <th class="py-2 px-3 font-semibold">狀態</th>
                <th class="py-2 px-3 font-semibold">時間窗</th>
                <th class="py-2 px-3 font-semibold">查詢式 / 備註</th>
              </tr>
            </thead>
            <tbody id="coverageTableBody" class="divide-y divide-slate-100"></tbody>
          </table>
        </div>
      </div>
    </section>
  </main>

  <script>
__GIST_SYNC_JS__
    const BRIEFING_ITEMS = {json.dumps(briefing_items, ensure_ascii=False, indent=2)};

    const RADAR_PAPERS = {json.dumps(radar_papers, ensure_ascii=False, indent=2)};

    const COVERAGE_ROWS = {json.dumps(coverage_rows, ensure_ascii=False, indent=2)};

    const COVERAGE_CHART_LABELS = {json.dumps(chart_labels, ensure_ascii=False)};
    const COVERAGE_CHART_DATA = {json.dumps(chart_data)};
    const TREND_SERIES = {json.dumps(trend_series, ensure_ascii=False)};

    const BOOKMARK_STORAGE_KEY = {json.dumps(bookmark_key)};
    const CURRENT_RUN_DATE = {json.dumps(date_str)};

    try {{
      if (window.self === window.top) {{
        if (window.HubGistSync) {{
          window.HubGistSync.recordReadChange(CURRENT_RUN_DATE, true);
          window.HubGistSync.schedulePush([BOOKMARK_STORAGE_KEY]);
        }} else {{
          const rm = JSON.parse(localStorage.getItem("daily_ai_info_hub_read_dates_v1") || "{{}}");
          rm[CURRENT_RUN_DATE] = true;
          localStorage.setItem("daily_ai_info_hub_read_dates_v1", JSON.stringify(rm));
        }}
      }}
    }} catch (e) {{}}

    let storedBookmarks = {{}};
    try {{ storedBookmarks = JSON.parse(localStorage.getItem(BOOKMARK_STORAGE_KEY) || "{{}}"); }} catch (e) {{}}
    const state = {{
      tab: "briefing",
      category: "all",
      search: "",
      savedOnly: false,
      radarTrack: "all",
      radarTag: "all",
      radarSavedOnly: false,
      expandedPapers: {{}},
      bookmarks: storedBookmarks
    }};

    let chartsInitialized = false;

    function esc(v) {{
      return String(v ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
    }}

    function saveBookmarks(changedId) {{
      try {{ localStorage.setItem(BOOKMARK_STORAGE_KEY, JSON.stringify(state.bookmarks)); }} catch (err) {{}}
      if (window.HubGistSync && changedId) {{
        window.HubGistSync.recordBookmarkChange(BOOKMARK_STORAGE_KEY, changedId, Boolean(state.bookmarks[changedId]));
        window.HubGistSync.schedulePush([BOOKMARK_STORAGE_KEY]);
      }}
      try {{
        if (window.parent && window.parent !== window) {{
          window.parent.postMessage({{ type: "daily_ai_info_hub_bookmarks_updated" }}, "*");
        }}
      }} catch (err) {{}}
    }}

    function switchTab(tab) {{
      state.tab = tab;
      document.querySelectorAll(".tab-btn").forEach(btn => {{
        const active = btn.dataset.tab === tab;
        btn.className = "tab-btn px-3.5 py-2 rounded-lg text-xs sm:text-sm font-semibold transition " + (active ? "tab-btn-active" : "tab-btn-idle border border-slate-200");
      }});
      ["briefing", "radar", "coverage"].forEach(id => {{
        document.getElementById("tab-" + id).classList.toggle("hidden", id !== tab);
      }});
      if (tab === "coverage") {{
        renderCoverageTable();
        if (!chartsInitialized) {{
          renderCharts();
          chartsInitialized = true;
        }}
      }}
    }}

    function updateSavedKpi() {{
      const count = Object.values(state.bookmarks).filter(Boolean).length;
      document.getElementById("kpiSavedCount").textContent = count;
    }}

    function renderBriefing() {{
      const q = state.search.trim().toLowerCase();
      const filtered = BRIEFING_ITEMS.filter(item => {{
        if (state.category !== "all" && item.category !== state.category) return false;
        if (state.savedOnly && !state.bookmarks[item.id]) return false;
        if (q && !(item.title + " " + item.summary + " " + item.source + " " + item.relevance).toLowerCase().includes(q)) return false;
        return true;
      }});
      document.getElementById("briefingMatchCount").textContent = filtered.length;
      const el = document.getElementById("briefingCards");
      el.innerHTML = filtered.length ? filtered.map(item => {{
        const saved = !!state.bookmarks[item.id];
        return `
          <article class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm flex flex-col justify-between gap-3">
            <div>
              <div class="flex items-start justify-between gap-2 mb-2">
                <div class="flex flex-wrap gap-1.5">
                  <span class="px-2 py-0.5 rounded text-[11px] font-semibold bg-slate-100 text-slate-800">${{esc(item.category)}}</span>
                  <span class="px-2 py-0.5 rounded text-[11px] font-medium bg-sky-50 text-sky-700 border border-sky-100">${{esc(item.badge || "")}}</span>
                </div>
                <button type="button" data-save-id="${{esc(item.id)}}" class="save-btn shrink-0 text-xs px-2 py-1 rounded border ${{saved ? 'bg-amber-50 border-amber-300 text-amber-800 font-semibold' : 'bg-white border-slate-200 text-slate-500 hover:bg-slate-50'}}">
                  ${{saved ? "★ 已收藏" : "☆ 收藏"}}
                </button>
              </div>
              <h3 class="text-sm sm:text-base font-bold text-slate-900 leading-snug mb-1.5">
                <a href="${{esc(item.url)}}" target="_blank" rel="noopener noreferrer" class="hover:text-sky-700 hover:underline">${{esc(item.title)}}</a>
              </h3>
              <p class="text-xs text-slate-600 leading-relaxed mb-2">${{esc(item.summary)}}</p>
              <div class="text-xs text-slate-700 bg-slate-50 border border-slate-100 rounded-lg p-2">
                <span class="font-semibold text-slate-900">研究關聯：</span>${{esc(item.relevance)}}
              </div>
            </div>
            <div class="flex items-center justify-between text-[11px] text-slate-500 pt-2 border-t border-slate-100">
              <span>${{esc(item.source)}} · ${{esc(item.date)}}</span>
              <a href="${{esc(item.url)}}" target="_blank" rel="noopener noreferrer" class="font-semibold text-sky-700 hover:underline">原始連結 ↗</a>
            </div>
          </article>`;
      }}).join("") : '<div class="col-span-full bg-white border border-slate-200 rounded-xl p-8 text-center text-sm text-slate-500">沒有符合目前篩選條件的項目。</div>';
    }}

    function renderRadar() {{
      const originCounts = {{}};
      const venueCounts = {{}};
      for (const p of RADAR_PAPERS) {{
        const org = p.source_origin || "Other";
        originCounts[org] = (originCounts[org] || 0) + 1;
        if (org === "Top Venue" && p.venue_name) {{
          venueCounts[p.venue_name] = (venueCounts[p.venue_name] || 0) + 1;
        }}
      }}
      document.getElementById("radarOriginStats").innerHTML =
        `<span class="font-bold text-slate-900 mr-1">今日論文來源組成 (${{RADAR_PAPERS.length}} 篇)：</span>` +
        Object.entries(originCounts).map(([k, v]) => `<span class="px-2 py-0.5 rounded bg-slate-100 text-slate-800 font-semibold">${{esc(k)}}: ${{v}}</span>`).join("") +
        Object.entries(venueCounts).map(([k, v]) => `<span class="px-2 py-0.5 rounded bg-indigo-50 text-indigo-800 border border-indigo-200 font-semibold">頂會 ${{esc(k)}}: ${{v}}</span>`).join("");

      const filtered = RADAR_PAPERS.filter(p => {{
        if (state.radarTrack !== "all" && p.track !== state.radarTrack) return false;
        if (state.radarTag !== "all" && !(p.tags || []).includes(state.radarTag)) return false;
        if (state.radarSavedOnly && !state.bookmarks[p.id]) return false;
        return true;
      }});
      document.getElementById("radarCards").innerHTML = filtered.length ? filtered.map(p => {{
        const open = !!state.expandedPapers[p.id];
        const saved = !!state.bookmarks[p.id];
        return `
          <article class="bg-white border border-slate-200 rounded-xl p-4 sm:p-5 shadow-sm">
            <div class="flex flex-col sm:flex-row sm:items-start sm:justify-between gap-2">
              <div>
                <div class="flex flex-wrap items-center gap-1.5 mb-1.5">
                  <span class="px-2 py-0.5 rounded text-[11px] font-semibold ${{p.track === 'core' ? 'bg-emerald-50 text-emerald-700 border border-emerald-200' : 'bg-purple-50 text-purple-700 border border-purple-200'}}">${{p.track === 'core' ? '個人研究相關' : '整體 AI 趨勢'}}</span>
                  <span class="px-2 py-0.5 rounded text-[11px] font-semibold ${{p.source_origin === 'Top Venue' ? 'bg-indigo-50 text-indigo-700 border border-indigo-200' : 'bg-sky-50 text-sky-700 border border-sky-200'}}">${{esc(p.venue_name || p.source_origin || p.status)}}</span>
                  <span class="px-2 py-0.5 rounded text-[11px] font-semibold bg-slate-100 text-slate-700">${{esc(p.status)}}</span>
                  <span class="px-2 py-0.5 rounded text-[11px] font-medium bg-slate-50 text-slate-600 border border-slate-200">${{esc(p.venue)}} · ${{esc(p.date)}}</span>
                  ${{(p.tags || []).map(t => `<span class="px-2 py-0.5 rounded text-[11px] bg-slate-50 text-slate-700 border border-slate-200">${{esc(t)}}</span>`).join("")}}
                </div>
                <h3 class="text-sm sm:text-base font-bold text-slate-900">
                  <a href="${{esc(p.url)}}" target="_blank" rel="noopener noreferrer" class="hover:text-sky-700 hover:underline">${{esc(p.title)}}</a>
                </h3>
              </div>
              <div class="flex items-center gap-2 shrink-0">
                <button type="button" data-save-id="${{esc(p.id)}}" class="save-btn px-2.5 py-1.5 rounded-lg text-xs border ${{saved ? 'bg-amber-50 border-amber-300 text-amber-800 font-semibold' : 'bg-white border-slate-300 text-slate-600 hover:bg-slate-50'}}">
                  ${{saved ? "★ 已收藏" : "☆ 收藏"}}
                </button>
                <button type="button" data-expand-id="${{esc(p.id)}}" class="expand-btn px-3 py-1.5 rounded-lg text-xs font-semibold border border-slate-300 bg-white text-slate-700 hover:bg-slate-50">
                  ${{open ? "收合細節 ▲" : "展開方法與限制 ▼"}}
                </button>
              </div>
            </div>
            <p class="text-xs text-slate-600 mt-2"><strong class="text-slate-800">核心問題：</strong>${{esc(p.problem)}}</p>
            <div class="${{open ? "mt-3 pt-3 border-t border-slate-100 grid grid-cols-1 md:grid-cols-2 gap-3 text-xs text-slate-700" : "hidden"}}">
              <div><strong class="text-slate-900">方法：</strong>${{esc(p.method)}}</div>
              <div><strong class="text-slate-900">結果：</strong>${{esc(p.results)}}</div>
              <div><strong class="text-slate-900">限制：</strong>${{esc(p.limits)}}</div>
              <div><strong class="text-slate-900">研究關聯：</strong>${{esc(p.alignment)}}</div>
            </div>
          </article>`;
      }}).join("") : '<div class="bg-white border border-slate-200 rounded-xl p-8 text-center text-sm text-slate-500">沒有符合目前篩選條件的論文。</div>';
    }}

    function renderCoverageTable() {{
      const st = document.getElementById("coverageStatusFilter").value;
      const q = document.getElementById("coverageSearch").value.trim().toLowerCase();
      const rows = COVERAGE_ROWS.filter(r => {{
        if (st !== "all" && r.status !== st) return false;
        if (q && !(r.source + " " + r.query + " " + r.note + " " + (r.url || "")).toLowerCase().includes(q)) return false;
        return true;
      }});
      const badgeMap = {{
        success_results: "bg-emerald-50 text-emerald-700 border-emerald-200",
        success_empty: "bg-slate-100 text-slate-700 border-slate-200",
        failed: "bg-rose-50 text-rose-700 border-rose-200",
        not_queried: "bg-amber-50 text-amber-700 border-amber-200",
        not_logged: "bg-amber-50 text-amber-700 border-amber-200"
      }};
      document.getElementById("coverageTableBody").innerHTML = rows.map(r => {{
        const srcCell = r.url
          ? `<a href="${{esc(r.url)}}" target="_blank" rel="noopener noreferrer" class="font-semibold text-sky-700 hover:text-sky-900 hover:underline inline-flex items-center gap-1">${{esc(r.source)}} <span class="text-[10px]">↗</span></a>`
          : `<span class="font-semibold text-slate-900">${{esc(r.source)}}</span>`;
        return `
        <tr class="hover:bg-slate-50 align-top">
          <td class="py-2 px-3 whitespace-nowrap">${{srcCell}}</td>
          <td class="py-2 px-3 whitespace-nowrap"><span class="px-2 py-0.5 rounded border text-[11px] font-medium ${{badgeMap[r.status] || ''}}">${{esc(r.status)}}</span></td>
          <td class="py-2 px-3 text-slate-600 whitespace-nowrap">${{esc(r.window)}}</td>
          <td class="py-2 px-3 text-slate-600">
            <div class="font-mono text-[11px] text-slate-800 break-all">${{esc(r.query)}}</div>
            <div class="text-slate-500 mt-0.5">${{esc(r.note)}}</div>
          </td>
        </tr>`;
      }}).join("");
    }}

    function renderCharts() {{
      new Chart(document.getElementById("chartCoverageStatus"), {{
        type: "doughnut",
        data: {{
          labels: COVERAGE_CHART_LABELS,
          datasets: [{{ data: COVERAGE_CHART_DATA, backgroundColor: ["#10b981", "#94a3b8", "#f43f5e"], borderWidth: 1 }}]
        }},
        options: {{ responsive: true, maintainAspectRatio: false, plugins: {{ legend: {{ position: "bottom" }} }} }}
      }});
      new Chart(document.getElementById("chartMultiDayTrend"), {{
        type: "bar",
        data: {{
          labels: TREND_SERIES.map(s => s.label),
          datasets: [
            {{ label: "成功查詢來源數", data: TREND_SERIES.map(s => s.queried), backgroundColor: "#0ea5e9", borderRadius: 4 }},
            {{ label: "非論文增量情報數", data: TREND_SERIES.map(s => s.briefing), backgroundColor: "#0f172a", borderRadius: 4 }},
            {{ label: "新增論文雷達數", data: TREND_SERIES.map(s => s.radar), backgroundColor: "#10b981", borderRadius: 4 }}
          ]
        }},
        options: {{ responsive: true, maintainAspectRatio: false, plugins: {{ legend: {{ position: "bottom" }} }}, scales: {{ y: {{ beginAtZero: true }} }} }}
      }});
    }}

    document.querySelectorAll(".tab-btn").forEach(btn => btn.addEventListener("click", () => switchTab(btn.dataset.tab)));
    document.getElementById("categoryFilters").addEventListener("click", e => {{
      const btn = e.target.closest(".cat-btn"); if (!btn) return;
      state.category = btn.dataset.cat;
      document.querySelectorAll(".cat-btn").forEach(b => {{
        b.className = b.dataset.cat === state.category ? "cat-btn px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 text-white" : "cat-btn px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-100 text-slate-700 hover:bg-slate-200";
      }});
      renderBriefing();
    }});
    document.getElementById("briefingSearch").addEventListener("input", e => {{ state.search = e.target.value; renderBriefing(); }});
    document.getElementById("btnToggleSavedOnly").addEventListener("click", e => {{
      state.savedOnly = !state.savedOnly;
      e.target.className = state.savedOnly ? "shrink-0 px-3 py-1.5 rounded-lg text-xs font-semibold border border-amber-400 bg-amber-50 text-amber-900" : "shrink-0 px-3 py-1.5 rounded-lg text-xs font-semibold border border-slate-300 bg-white text-slate-700 hover:bg-slate-100";
      renderBriefing();
    }});
    document.getElementById("briefingCards").addEventListener("click", e => {{
      const btn = e.target.closest(".save-btn"); if (!btn) return;
      const id = btn.dataset.saveId; state.bookmarks[id] = !state.bookmarks[id];
      saveBookmarks(id); updateSavedKpi(); renderBriefing(); renderRadar();
    }});
    document.getElementById("radarTrackFilters").addEventListener("click", e => {{
      const btn = e.target.closest(".rtrack-btn"); if (!btn) return;
      state.radarTrack = btn.dataset.rtrack;
      document.querySelectorAll(".rtrack-btn").forEach(b => {{
        b.className = b.dataset.rtrack === state.radarTrack ? "rtrack-btn px-2.5 py-1 rounded-md text-xs font-semibold bg-slate-900 text-white" : "rtrack-btn px-2.5 py-1 rounded-md text-xs font-semibold text-slate-700 hover:bg-white";
      }});
      renderRadar();
    }});
    document.getElementById("radarTagFilter").addEventListener("change", e => {{ state.radarTag = e.target.value; renderRadar(); }});
    document.getElementById("btnToggleRadarSavedOnly").addEventListener("click", e => {{
      state.radarSavedOnly = !state.radarSavedOnly;
      e.target.className = state.radarSavedOnly ? "shrink-0 px-3 py-1.5 rounded-lg text-xs font-semibold border border-amber-400 bg-amber-50 text-amber-900" : "shrink-0 px-3 py-1.5 rounded-lg text-xs font-semibold border border-slate-300 bg-white text-slate-700 hover:bg-slate-100";
      renderRadar();
    }});
    document.getElementById("radarCards").addEventListener("click", e => {{
      const saveBtn = e.target.closest(".save-btn");
      if (saveBtn) {{
        const id = saveBtn.dataset.saveId;
        state.bookmarks[id] = !state.bookmarks[id];
        saveBookmarks(id); updateSavedKpi(); renderRadar(); renderBriefing();
        return;
      }}
      const expBtn = e.target.closest(".expand-btn");
      if (expBtn) {{
        const id = expBtn.dataset.expandId;
        state.expandedPapers[id] = !state.expandedPapers[id];
        renderRadar();
      }}
    }});
    document.getElementById("coverageStatusFilter").addEventListener("change", renderCoverageTable);
    document.getElementById("coverageSearch").addEventListener("input", renderCoverageTable);

    updateSavedKpi(); renderBriefing(); renderRadar();
    if (window.HubGistSync && window.HubGistSync.isConfigured()) {{
      const stEl = document.getElementById("dailyGistStatus");
      window.HubGistSync.subscribe(ev => {{
        if (!stEl) return;
        stEl.classList.remove("hidden");
        if (ev.status === "syncing") stEl.textContent = "☁ 同步中...";
        else if (ev.config && ev.config.lastError) stEl.textContent = "☁ 同步異常";
        else stEl.textContent = "☁ 跨裝置已同步";
        if (ev.localChanged) {{
          try {{ state.bookmarks = JSON.parse(localStorage.getItem(BOOKMARK_STORAGE_KEY) || "{{}}"); }} catch (e) {{}}
          updateSavedKpi(); renderBriefing(); renderRadar();
        }}
      }});
      if (window.self === window.top) window.HubGistSync.syncNow([BOOKMARK_STORAGE_KEY]);
    }}
  </script>
</body>
</html>
"""

    out_html = out_html.replace("__GIST_SYNC_JS__", GIST_SYNC_JS)
    out_path = run_dir / "daily_ai_info_hub.html"
    out_path.write_text(out_html, encoding="utf-8")
    return out_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Build daily-ai-info-hub daily HTML dashboards from run_data.json.")
    parser.add_argument("--date", help="Target date YYYY-MM-DD")
    parser.add_argument("--all", action="store_true", help="Rebuild all runs containing run_data.json")
    parser.add_argument("--allow-paper-overlap", action="store_true", help="Skip non-paper check on briefing_items")
    args = parser.parse_args()

    if not args.date and not args.all:
        parser.error("Provide --date YYYY-MM-DD or --all")

    dates = []
    if args.all:
        dates = sorted(p.parent.name for p in ROOT.glob("runs/????-??-??/run_data.json"))
    else:
        dates = [args.date]

    for d in dates:
        out = build_html(d, allow_paper_overlap=args.allow_paper_overlap)
        print(f"Generated {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
