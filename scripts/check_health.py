"""Check OAuth credential age, latest run failures, and privacy audit state for Hub alerts."""
from datetime import datetime, timezone
from pathlib import Path
import csv
import json
import os
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from privacy_audit import run_audit  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CREDS_DIR = Path(os.environ.get("WORKSPACE_MCP_CREDENTIALS_DIR", str(Path.home() / ".google_workspace_mcp/credentials")))


def check_oauth_health() -> tuple[dict, list[dict]]:
    alerts: list[dict] = []
    cred_files = sorted(p for p in CREDS_DIR.glob("*.json") if p.name != "oauth_states.json") if CREDS_DIR.is_dir() else []

    if not cred_files:
        alerts.append({
            "id": "oauth-missing",
            "level": "error",
            "title": "Gmail OAuth 憑證尚未設定或已移除",
            "detail": "本機找不到有效的 Gmail OAuth Token，排程將處於降級模式，請重新完成 Google OAuth 授權。",
        })
        return {"status": "missing", "age_days": None, "testing_days_left": None}, alerts

    newest = max(cred_files, key=lambda p: p.stat().st_mtime)
    age_seconds = max(0.0, datetime.now().timestamp() - newest.stat().st_mtime)
    age_days = round(age_seconds / 86400.0, 1)
    # Google Cloud OAuth apps in "Testing" publishing status expire refresh tokens after 7 days.
    days_left = round(max(0.0, 7.0 - age_days), 1)

    if age_days >= 6.5:
        alerts.append({
            "id": "oauth-expiring-urgent",
            "level": "error",
            "title": "緊急提醒：Gmail OAuth Refresh Token 可能即將到期（Testing 模式 7 天限制）",
            "detail": f"目前授權憑證已使用 {age_days} 天。若 Google Cloud App 仍為 Testing 狀態，第 7 天後自動排程將無法讀信，建議立即重新授權或於 Google Cloud Console 將 App 切換發布狀態。",
        })
    elif age_days >= 5.0:
        alerts.append({
            "id": "oauth-expiring-soon",
            "level": "warning",
            "title": f"Gmail OAuth 授權即將滿 7 天（預計剩餘約 {days_left} 天）",
            "detail": f"目前授權憑證已使用 {age_days} 天；若您的 Google Cloud OAuth App 處於 Testing 模式，請留意於第 7 天前更新授權，以免每日電子報排程中斷。",
        })

    return {"status": "ok", "age_days": age_days, "testing_days_left": days_left}, alerts


WAF_AUX_SOURCES = {"IEEE Xplore", "ACM DL"}


def check_latest_coverage() -> list[dict]:
    alerts: list[dict] = []
    cov_files = sorted(ROOT.glob("runs/????-??-??/coverage.csv"))
    if not cov_files:
        return alerts
    latest = cov_files[-1]
    run_date = latest.parent.name
    failed_sources = []
    waf_skipped = []
    with latest.open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            if row.get("status") == "failed":
                src = row.get("source", "unknown")
                if src in WAF_AUX_SOURCES:
                    waf_skipped.append(src)
                else:
                    failed_sources.append(src)
    if failed_sources:
        extra = f"（另有付費牆/WAF 次要來源略過警告：{', '.join(waf_skipped)}）" if waf_skipped else ""
        alerts.append({
            "id": f"coverage-failed-{run_date}",
            "level": "warning",
            "title": f"{run_date} 來源查詢出現降級（{len(failed_sources)} 項失敗）",
            "detail": f"失敗來源：{', '.join(failed_sources)}。請檢查對應連接器與執行日誌。{extra}",
        })
    return alerts


def main() -> None:
    oauth_info, alerts = check_oauth_health()
    alerts.extend(check_latest_coverage())

    audit = run_audit()
    if not audit["passed"]:
        alerts.append({
            "id": "privacy-audit-failed",
            "level": "error",
            "title": "隱私安全掃描偵測到待處理項目",
            "detail": f"發現 {len(audit['public_findings'])} 筆公開輸出異常與 {len(audit['repo_findings'])} 筆倉儲異常，已阻擋公開發布，請立即檢視。",
        })

    payload = {
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "oauth": oauth_info,
        "privacy_passed": audit["passed"],
        "public_files_scanned": audit["public_files_scanned"],
        "alerts": alerts,
    }
    out = ROOT / "state/system_alerts.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Health check complete: oauth={oauth_info['status']} (age={oauth_info['age_days']}d), privacy_passed={audit['passed']}, alerts={len(alerts)}")


if __name__ == "__main__":
    main()
