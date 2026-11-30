from pathlib import Path
import csv
import json
import os
import re

root = Path(__file__).resolve().parent.parent

required_files = [
    "AGENTS.md",
    "README.md",
    "config/AOS.md",
    "config/SOURCES.yaml",
    "config/RESEARCH_PROFILE.md",
    "config/BRIEFING_TEMPLATE.md",
    "config/COVERAGE_LOG.md",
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

pii_pattern = re.compile(
    r"[A-Za-z0-9._%+-]+@gmail\.com|mail\.google\.com|authuser=|"
    r"tldrnewsletter\.com/unsubscribe|refer\.tldr\.tech|beehiiv\.com/unsubscribe|"
    r"statementdog\.com/ahoy/messages|wegreened|wenzo\.com|"
    r"hertzgoldoffers|marriottbonvoy|southwestairlines|client_secret|GOCSPX-",
    re.IGNORECASE,
)

public_files = [p for p in sorted(root.glob("runs/**/*")) if p.is_file()]
if (root / "index.html").is_file():
    public_files.append(root / "index.html")

for pub_file in public_files:
    text = pub_file.read_text(encoding="utf-8", errors="ignore")
    match = pii_pattern.search(text)
    assert not match, f"Unsanitized PII/private link found in {pub_file}: {match.group(0)}"

print(f"daily-ai-info-hub validation PASS ({len(dedup_lines)} dedup records verified, {len(public_files)} public files sanitized)")
