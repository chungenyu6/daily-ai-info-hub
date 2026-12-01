"""Resolve the best currently available agy CLI model for coordinator or worker roles."""
import argparse
import re
import subprocess

COORDINATOR_PREFERENCE = [
    "claude-opus-4-6-thinking",
    "gemini-4-hydrogen-high",
    "gemini-4-hydrogen-xhigh",
    "gemini-4-hydrogen-medium",
    "claude-sonnet-4-6",
]

WORKER_PREFERENCE = [
    "gemini-3.8-flash-high",
    "gemini-3.8-flash-medium",
    "gemini-4-hydrogen-low",
    "claude-sonnet-4-6",
    "gemini-4-hydrogen-medium",
    "gemini-4-hydrogen-high",
]


def get_available_models() -> list[str]:
    try:
        out = subprocess.check_output(
            ["agy", "models"],
            stderr=subprocess.STDOUT,
            text=True,
            timeout=20,
        )
    except Exception:
        return []
    models = []
    for line in out.splitlines():
        m = re.match(r"^\s*([a-z0-9][a-z0-9._-]+)\s{2,}", line.strip())
        if m:
            models.append(m.group(1))
    return models


def resolve_model(role: str, preferred: str | None = None) -> str:
    available = get_available_models()
    if preferred and preferred in available:
        return preferred
    prefs = COORDINATOR_PREFERENCE if role == "coordinator" else WORKER_PREFERENCE
    for candidate in prefs:
        if candidate in available:
            return candidate
    return available[0] if available else ""


def main() -> None:
    parser = argparse.ArgumentParser(description="Resolve active agy model id.")
    parser.add_argument("--role", choices=["coordinator", "worker"], default="worker")
    parser.add_argument("--prefer", default="")
    args = parser.parse_args()
    print(resolve_model(args.role, args.prefer or None))


if __name__ == "__main__":
    main()
