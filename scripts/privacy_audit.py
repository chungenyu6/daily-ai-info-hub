"""Comprehensive privacy and public-release sanitizer audit for daily-ai-info-hub."""
from datetime import datetime, timezone
from pathlib import Path
import argparse
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent.parent

PUBLIC_PII_PATTERNS = {
    "personal_email": re.compile(r"[A-Za-z0-9._%+-]+@gmail\.com", re.I),
    "gmail_private_url": re.compile(r"mail\.google\.com/(?!mail/u/0/?(?:[\"'<\s]|$))|authuser=", re.I),
    "newsletter_tracking_token": re.compile(
        r"tldrnewsletter\.com/unsubscribe|refer\.tldr\.tech|beehiiv\.com/unsubscribe|"
        r"statementdog\.com/ahoy/messages|hub\.sparklp\.co",
        re.I,
    ),
    "private_non_ai_keyword": re.compile(
        r"wegreened|wenzo\.com|hertzgoldoffers|marriottbonvoy|southwestairlines|"
        r"americanexpress|nextcup|rexpandjob",
        re.I,
    ),
    "oauth_secret_or_callback": re.compile(
        r"client_secret|GOCSPX-|refresh_token|oauth2callback|axv2_[A-Za-z0-9]{12,}|github_pat_[A-Za-z0-9_]{20,}|ghp_[A-Za-z0-9]{20,}",
        re.I,
    ),
}

REPO_SECRET_PATTERNS = {
    "oauth_secret_or_token": re.compile(r"GOCSPX-|\"refresh_token\"\s*:|oauth2callback|axv2_[A-Za-z0-9]{12,}|github_pat_[A-Za-z0-9_]{20,}|ghp_[A-Za-z0-9]{20,}", re.I),
    "private_non_ai_keyword": PUBLIC_PII_PATTERNS["private_non_ai_keyword"],
    "newsletter_tracking_token": PUBLIC_PII_PATTERNS["newsletter_tracking_token"],
}


def scan_files(paths: list[Path], patterns: dict[str, re.Pattern]) -> list[dict]:
    findings = []
    for p in paths:
        if not p.is_file():
            continue
        text = p.read_text(encoding="utf-8", errors="ignore")
        rel = str(p.relative_to(ROOT))
        for label, pat in patterns.items():
            for m in pat.finditer(text):
                # Allow documented rule examples inside AGENTS/BRIEFING/validate/privacy_audit itself
                if rel in {"AGENTS.md", "CLAUDE.md", "GEMINI.md", "config/BRIEFING_TEMPLATE.md", "scripts/validate.py", "scripts/privacy_audit.py"}:
                    continue
                line = text[:m.start()].count("\n") + 1
                findings.append({"file": rel, "line": line, "category": label})
    return findings


def run_audit() -> dict:
    public_files = [p for p in sorted(ROOT.glob("runs/**/*")) if p.is_file()]
    if (ROOT / "index.html").is_file():
        public_files.append(ROOT / "index.html")

    public_findings = scan_files(public_files, PUBLIC_PII_PATTERNS)

    try:
        tracked = subprocess.check_output(["git", "-C", str(ROOT), "ls-files"], text=True).splitlines()
        repo_files = [ROOT / rel for rel in tracked]
    except Exception:
        repo_files = public_files

    repo_findings = scan_files(repo_files, REPO_SECRET_PATTERNS)

    config_email_present = False
    sources_path = ROOT / "config/SOURCES.yaml"
    if sources_path.is_file():
        config_email_present = bool(PUBLIC_PII_PATTERNS["personal_email"].search(sources_path.read_text(encoding="utf-8")))

    return {
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "public_files_scanned": len(public_files),
        "repo_files_scanned": len(repo_files),
        "public_findings": public_findings,
        "repo_findings": repo_findings,
        "config_email_in_sources_yaml": config_email_present,
        "passed": len(public_findings) == 0 and len(repo_findings) == 0,
    }


def format_markdown(report: dict) -> str:
    status_badge = "PASS" if report["passed"] else "FAIL"
    lines = [
        f"## 隱私與公開資料 Double-Check 稽核結果（{status_badge}）",
        f"- **稽核時間 (UTC)**：`{report['checked_at']}`",
        f"- **公開網站檔案掃描（`index.html` + `runs/**/*`）**：共 `{report['public_files_scanned']}` 檔，異常 `{len(report['public_findings'])}` 筆",
        f"- **Git 追蹤全檔案安全掃描（Token/Secret/私人關鍵字）**：共 `{report['repo_files_scanned']}` 檔，異常 `{len(report['repo_findings'])}` 筆",
        f"- **設定檔信箱狀態**：`config/SOURCES.yaml` {'含設定用信箱欄位（不發布至 GitHub Pages `_site/`）' if report['config_email_in_sources_yaml'] else '未包含信箱字串'}",
    ]
    if report["public_findings"] or report["repo_findings"]:
        lines.append("- **待處理異常清單**：")
        for f in report["public_findings"] + report["repo_findings"]:
            lines.append(f"  - `{f['file']}:{f['line']}` ({f['category']})")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run privacy & public release audit.")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    parser.add_argument("--markdown", action="store_true", help="Print Markdown summary")
    parser.add_argument("--out", help="Optional path to write Markdown or JSON report")
    args = parser.parse_args()

    report = run_audit()
    if args.json:
        out_text = json.dumps(report, ensure_ascii=False, indent=2)
    else:
        out_text = format_markdown(report)

    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(out_text + "\n", encoding="utf-8")

    print(out_text)
    if not report["passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
