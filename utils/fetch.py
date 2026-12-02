"""Download Advent of Code puzzle input for a given year and day.

Usage:
    python utils/fetch.py 2026 1

Reads your session cookie from the AOC_SESSION environment variable
(or a local .env file at the repo root containing AOC_SESSION=...).
"""

from __future__ import annotations

import argparse
import sys
import urllib.request
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils.session import REPO_ROOT, USER_AGENT, load_session_cookie


def fetch_input(year: int, day: int, *, force: bool = False) -> Path:
    day_dir = REPO_ROOT / str(year) / f"{day:02d}"
    day_dir.mkdir(parents=True, exist_ok=True)

    data_file = day_dir / "data.txt"
    example_file = day_dir / "example.txt"
    if not example_file.exists():
        example_file.touch()

    if data_file.exists() and data_file.stat().st_size > 0 and not force:
        print(f"Already exists: {data_file} (use --force to re-download)")
        return data_file

    session = load_session_cookie()
    url = f"https://adventofcode.com/{year}/day/{day}/input"
    req = urllib.request.Request(
        url,
        headers={
            "Cookie": f"session={session}",
            "User-Agent": USER_AGENT,
        },
    )
    with urllib.request.urlopen(req) as response:
        content = response.read().decode("utf-8")

    data_file.write_text(content, encoding="utf-8")
    print(f"Saved {len(content.splitlines())} lines to {data_file}")
    return data_file


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Fetch Advent of Code puzzle input.")
    parser.add_argument("year", type=int, help="AoC year (e.g. 2026)")
    parser.add_argument("day", type=int, help="AoC day (1-25)")
    parser.add_argument(
        "--force", action="store_true", help="Overwrite existing data.txt"
    )
    args = parser.parse_args(argv)
    fetch_input(args.year, args.day, force=args.force)


if __name__ == "__main__":
    main(sys.argv[1:])
