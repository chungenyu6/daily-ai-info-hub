"""Package daily-ai-info-hub rules, code, and state into a monthly archive zip."""
from datetime import datetime
from pathlib import Path
import argparse
import os
import zipfile

root = Path(__file__).resolve().parent.parent

INCLUDE_PATHS = [
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    "README.md",
    ".gitignore",
    ".github",
    "config",
    "scripts",
    "state",
]


def add_path_to_zip(zf: zipfile.ZipFile, target: Path, base: Path) -> int:
    count = 0
    if target.is_symlink():
        info = zipfile.ZipInfo(str(target.relative_to(base)))
        info.create_system = 3
        info.external_attr = (0o120777 << 16)
        zf.writestr(info, os.readlink(target))
        return 1
    if target.is_file():
        zf.write(target, str(target.relative_to(base)))
        return 1
    if target.is_dir():
        for child in sorted(target.iterdir()):
            if child.name == "__pycache__" or child.suffix == ".pyc":
                continue
            count += add_path_to_zip(zf, child, base)
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description="Bundle monthly rules/code archive.")
    parser.add_argument("--month", default=datetime.now().strftime("%Y-%m"), help="YYYY-MM label")
    args = parser.parse_args()

    archive_dir = root / "archive"
    archive_dir.mkdir(parents=True, exist_ok=True)
    out_zip = archive_dir / f"daily-ai-info-hub-{args.month}.zip"

    total = 0
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for rel in INCLUDE_PATHS:
            p = root / rel
            if p.exists() or p.is_symlink():
                total += add_path_to_zip(zf, p, root)

    print(f"Created {out_zip} ({total} entries)")


if __name__ == "__main__":
    main()
