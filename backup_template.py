#!/usr/bin/env python3
import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

def newest_mtime(files: list[Path]) -> float:
    return max(f.stat().st_mtime for f in files)

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Starter template for backup presence and freshness checks. Not production ready."
    )
    parser.add_argument("path", help="Backup folder path")
    parser.add_argument("--pattern", default="*", help="Glob pattern, default is all files")
    parser.add_argument("--max_age_hours", type=float, default=48.0, help="Max allowed age in hours for newest backup")
    args = parser.parse_args()

    folder = Path(args.path)
    if not folder.exists() or not folder.is_dir():
        print(f"CRITICAL , folder not found: {folder}")
        print("Exit code: 2")
        return 2

    files = [p for p in folder.glob(args.pattern) if p.is_file()]
    if not files:
        print(f"CRITICAL , no backup files found in {folder} with pattern {args.pattern}")
        print("Exit code: 2")
        return 2

    now = datetime.now(timezone.utc).timestamp()
    newest = newest_mtime(files)
    age_hours = (now - newest) / 3600.0

    newest_file = max(files, key=lambda p: p.stat().st_mtime)

    if age_hours > args.max_age_hours:
        print(f"WARNING , newest backup is old , {age_hours:.1f} hours , file {newest_file.name}")
        print("Exit code: 1")
        return 1

    print(f"OK , newest backup age {age_hours:.1f} hours , file {newest_file.name}")
    print("Exit code: 0")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
