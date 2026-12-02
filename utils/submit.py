"""Submit an Advent of Code answer for a given year, day, and part.

Usage:
    python utils/submit.py 2026 1 1 485695285

Reads your session cookie from the AOC_SESSION environment variable
(or a local .env file at the repo root containing AOC_SESSION=...).
"""

from __future__ import annotations

import argparse
import html
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils.session import USER_AGENT, load_session_cookie


def _extract_article(page_html: str) -> str:
    match = re.search(r"<article>(.*?)</article>", page_html, re.DOTALL | re.IGNORECASE)
    if not match:
        return "Could not parse response from Advent of Code."
    text = re.sub(r"<[^>]+>", "", match.group(1))
    return " ".join(html.unescape(text).split())


def submit_answer(year: int, day: int, part: int, answer: str | int) -> str:
    """POST an answer to adventofcode.com and return the response message."""
    if part not in (1, 2):
        raise ValueError("part must be 1 or 2")

    session = load_session_cookie()
    url = f"https://adventofcode.com/{year}/day/{day}/answer"
    data = urllib.parse.urlencode(
        {"level": str(part), "answer": str(answer)}
    ).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=data,
        method="POST",
        headers={
            "Cookie": f"session={session}",
            "User-Agent": USER_AGENT,
            "Content-Type": "application/x-www-form-urlencoded",
        },
    )
    with urllib.request.urlopen(req) as response:
        page_html = response.read().decode("utf-8")

    message = _extract_article(page_html)
    print(message)
    return message


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Submit an Advent of Code answer.")
    parser.add_argument("year", type=int, help="AoC year (e.g. 2026)")
    parser.add_argument("day", type=int, help="AoC day (1-25)")
    parser.add_argument("part", type=int, choices=(1, 2), help="Puzzle part (1 or 2)")
    parser.add_argument("answer", help="Answer value to submit")
    args = parser.parse_args(argv)
    submit_answer(args.year, args.day, args.part, args.answer)


if __name__ == "__main__":
    main(sys.argv[1:])
