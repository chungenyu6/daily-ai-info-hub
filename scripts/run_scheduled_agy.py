"""Run an Antigravity CLI scheduled prompt and automatically clean up its ephemeral session tree."""
from pathlib import Path
import argparse
import json
import os
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
UUID_RE = re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b")


def extract_json_payload(raw: str) -> dict | None:
    obj = None
    for ln in raw.splitlines():
        ln = ln.strip()
        if ln.startswith("{") and ln.endswith("}"):
            try:
                parsed = json.loads(ln)
                if isinstance(parsed, dict) and ("conversation_id" in parsed or "status" in parsed):
                    obj = parsed
            except json.JSONDecodeError:
                pass
    if obj is not None:
        return obj
    try:
        parsed = json.loads(raw.strip())
        if isinstance(parsed, dict):
            return parsed
    except json.JSONDecodeError:
        pass
    return None


def collect_child_cids(root_cid: str) -> list[str]:
    """Read subagent conversation IDs spawned by root_cid before cleaning root_cid."""
    seen: set[str] = {root_cid}
    queue: list[str] = [root_cid]
    children: list[str] = []
    brain_dir = Path.home() / ".gemini/antigravity-cli/brain"
    while queue:
        cid = queue.pop(0)
        for log_name in ("transcript.jsonl", "transcript_full.jsonl"):
            log_path = brain_dir / cid / ".system_generated/logs" / log_name
            if not log_path.is_file():
                continue
            text = log_path.read_text(encoding="utf-8", errors="ignore")
            for found in re.findall(r'"conversationId"\s*:\s*"([0-9a-f-]{36})"', text):
                if found not in seen:
                    seen.add(found)
                    children.append(found)
                    queue.append(found)
    return children


def clean_sessions(cids: list[str]) -> str:
    clean_ids = [c for c in cids if UUID_RE.fullmatch(c)]
    if not clean_ids:
        return "no valid conversation IDs to clean"
    proc = subprocess.run(
        ["agy", "conversations", "clean", "-y", *clean_ids],
        capture_output=True,
        text=True,
        check=False,
    )
    out = (proc.stdout or proc.stderr or "").strip()
    if proc.returncode == 0:
        return out
    # Fallback: clean one by one in case agy cascade-deleted children already
    msgs = []
    for cid in clean_ids:
        p = subprocess.run(
            ["agy", "conversations", "clean", "-y", cid],
            capture_output=True,
            text=True,
            check=False,
        )
        msg = (p.stdout or p.stderr or "").strip()
        if msg:
            msgs.append(msg)
    return " | ".join(msgs)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run scheduled agy -p with automatic session cleanup.")
    parser.add_argument("--prompt", required=True, help="Prompt string for agy -p")
    parser.add_argument("--model", default="", help="Optional model ID")
    parser.add_argument("--timeout", default="900s", help="Print timeout passed to agy")
    parser.add_argument("--keep-session", action="store_true", help="Do not delete ephemeral session after run")
    args = parser.parse_args()

    env = os.environ.copy()
    env.setdefault("PATH", f"{Path.home() / '.local/bin'}:/usr/local/bin:/usr/bin:/bin")
    env.setdefault("SSH_CONNECTION", "127.0.0.1 0 127.0.0.1 22")

    agy_bin = str(Path.home() / ".local/bin/agy")
    cmd = [
        agy_bin,
        "-p",
        args.prompt,
        "--output-format",
        "json",
        "--dangerously-skip-permissions",
        "--print-timeout",
        args.timeout,
    ]
    if args.model:
        cmd.extend(["--model", args.model])

    proc = subprocess.run(cmd, cwd=str(ROOT), env=env, capture_output=True, text=True)
    obj = extract_json_payload(proc.stdout)

    if obj is None:
        if proc.stdout:
            print(proc.stdout)
        if proc.stderr:
            sys.stderr.write(proc.stderr)
        sys.exit(proc.returncode or 1)

    cid = str(obj.get("conversation_id", "")).strip()
    children = collect_child_cids(cid) if cid else []

    if cid and not args.keep_session:
        summary = clean_sessions([cid, *children])
        print(f"[auto-cleanup] {summary}", file=sys.stderr)

    if obj.get("status") != "SUCCESS" or proc.returncode != 0:
        err = obj.get("error") or proc.stderr or proc.stdout
        sys.stderr.write(str(err).strip() + "\n")
        sys.exit(proc.returncode or 1)

    response = str(obj.get("response", "")).strip()
    if response:
        print(response)


if __name__ == "__main__":
    main()
