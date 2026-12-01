"""Run multiple mechanical extraction/summarization worker jobs in parallel with auto-cleanup."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import argparse
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent


def run_one(idx: int, task: dict, role: str, model: str) -> dict:
    target = task["prompt"] if "prompt" in task else task["url"]
    cmd = [str(ROOT / "scripts/run_worker.sh"), target, "--role", role]
    if model:
        cmd.extend(["--model", model])
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=200)
    return {
        "index": idx,
        "label": task.get("label", target[:60]),
        "ok": proc.returncode == 0,
        "output": proc.stdout.strip(),
        "error": proc.stderr.strip(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Execute parallel worker tasks.")
    parser.add_argument("tasks_json", help="Path to JSON array of {label, url|prompt} objects")
    parser.add_argument("--max-workers", type=int, default=4)
    parser.add_argument("--role", choices=["worker", "coordinator"], default="worker")
    parser.add_argument("--model", default="")
    args = parser.parse_args()

    tasks = json.loads(Path(args.tasks_json).read_text(encoding="utf-8"))
    results = []
    with ThreadPoolExecutor(max_workers=args.max_workers) as pool:
        futs = [pool.submit(run_one, i, t, args.role, args.model) for i, t in enumerate(tasks)]
        for fut in as_completed(futs):
            results.append(fut.result())

    results.sort(key=lambda r: r["index"])
    print(json.dumps(results, ensure_ascii=False, indent=2))
    if not all(r["ok"] for r in results):
        sys.exit(1)


if __name__ == "__main__":
    main()
