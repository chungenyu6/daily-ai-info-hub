from pathlib import Path
import csv
import json
import os
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from privacy_audit import run_audit  # noqa: E402

root = Path(__file__).resolve().parent.parent

required_files = [
    "AGENTS.md",
    "README.md",
    "config/AOS.md",
    "config/SOURCES.yaml",
    "config/RESEARCH_PROFILE.md",
    "config/BRIEFING_TEMPLATE.md",
    "config/COVERAGE_LOG.md",
    "config/WEEKLY_REVIEW.md",
    "config/MONTHLY_REVIEW.md",
    "config/venues.json",
    "config/CHANGELOG.md",
    "state/dedup_index.jsonl",
]

for rel in required_files:
    assert (root / rel).is_file(), f"Missing required file: {rel}"

for link_name in ["CLAUDE.md", "GEMINI.md"]:
    lp = root / link_name
    assert lp.exists(), f"Missing symlink/file: {link_name}"
    if lp.is_symlink():
        assert os.readlink(lp) == "AGENTS.md", f"{link_name} must point to AGENTS.md"

dedup_lines = [ln for ln in (root / "state/dedup_index.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()]
for i, ln in enumerate(dedup_lines, 1):
    obj = json.loads(ln)
    assert all(k in obj for k in ("id", "url", "title", "first_seen", "status")), f"Invalid dedup row {i}"

for cov in sorted(root.glob("runs/*/coverage.csv")):
    rows = list(csv.DictReader(cov.open(encoding="utf-8")))
    assert len({r["source"] for r in rows}) == len(rows), f"Duplicate source in {cov}"
    assert all(r["status"] in {"success_results", "success_empty", "failed", "not_queried"} for r in rows), f"Invalid status in {cov}"
    assert all(r["query"] for r in rows if r["status"].startswith("success")), f"Missing query on success row in {cov}"

alerts_path = root / "state/system_alerts.json"
if alerts_path.is_file():
    alerts_obj = json.loads(alerts_path.read_text(encoding="utf-8"))
    assert "oauth" in alerts_obj and "alerts" in alerts_obj, "Invalid state/system_alerts.json schema"

audit = run_audit()
assert audit["passed"], f"Privacy audit failed: public={audit['public_findings']}, repo={audit['repo_findings']}"

print(
    f"daily-ai-info-hub validation PASS ({len(dedup_lines)} dedup records verified, "
    f"{audit['public_files_scanned']} public files sanitized)"
)
