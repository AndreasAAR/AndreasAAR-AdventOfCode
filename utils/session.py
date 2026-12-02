"""Shared Advent of Code session and request configuration."""

from __future__ import annotations

import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
USER_AGENT = "github.com/AndreasAAR/AndreasAAR-AdventOfCode (personal AoC helper)"


def load_session_cookie() -> str:
    """Read AOC_SESSION from the environment or the repo-root .env file."""
    session = os.environ.get("AOC_SESSION", "").strip()
    if session:
        return session

    env_file = REPO_ROOT / ".env"
    if env_file.exists():
        for raw_line in env_file.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            if key.strip() == "AOC_SESSION":
                return value.strip().strip('"').strip("'")

    raise SystemExit(
        "AOC_SESSION not found. Set the AOC_SESSION environment variable "
        "or add AOC_SESSION=<your_cookie> to .env in the repo root."
    )
