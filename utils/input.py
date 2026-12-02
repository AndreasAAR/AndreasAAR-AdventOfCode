"""Helpers for reading Advent of Code puzzle input files."""

from __future__ import annotations

import inspect
from pathlib import Path


def _caller_dir() -> Path:
    """Return the directory of the first caller outside the utils package."""
    utils_dir = Path(__file__).resolve().parent
    for frame_info in inspect.stack()[1:]:
        frame_path = Path(frame_info.filename).resolve()
        if not frame_path.is_relative_to(utils_dir):
            return frame_path.parent
    return Path.cwd()


def input_path(
    filename: str = "data.txt",
    *,
    example: bool = False,
    base_dir: str | Path | None = None,
) -> Path:
    """Resolve an input file relative to the calling day's script directory."""
    target = "example.txt" if example else filename
    directory = Path(base_dir) if base_dir is not None else _caller_dir()
    return directory / target


def read_text(
    filename: str = "data.txt",
    *,
    example: bool = False,
    strip: bool = True,
    base_dir: str | Path | None = None,
) -> str:
    """Read the entire input file as a single string."""
    path = input_path(filename, example=example, base_dir=base_dir)
    text = path.read_text(encoding="utf-8")
    return text.strip() if strip else text


def read_lines(
    filename: str = "data.txt",
    *,
    example: bool = False,
    strip: bool = True,
    skip_empty: bool = True,
    base_dir: str | Path | None = None,
) -> list[str]:
    """Read the input file into a list of lines."""
    path = input_path(filename, example=example, base_dir=base_dir)
    lines = path.read_text(encoding="utf-8").splitlines()
    if strip:
        lines = [line.strip() for line in lines]
    if skip_empty:
        lines = [line for line in lines if line]
    return lines


def read_ints(
    filename: str = "data.txt",
    *,
    example: bool = False,
    base_dir: str | Path | None = None,
) -> list[int]:
    """Read one integer per line from the input file."""
    return [
        int(line)
        for line in read_lines(filename, example=example, base_dir=base_dir)
    ]


def read_blocks(
    filename: str = "data.txt",
    *,
    example: bool = False,
    base_dir: str | Path | None = None,
) -> list[list[str]]:
    """Split input by blank lines into groups of lines."""
    text = read_text(filename, example=example, strip=True, base_dir=base_dir)
    return [block.splitlines() for block in text.split("\n\n")]


def read_grid(
    filename: str = "data.txt",
    *,
    example: bool = False,
    base_dir: str | Path | None = None,
) -> list[list[str]]:
    """Read the input file as a 2D character grid."""
    return [
        list(line)
        for line in read_lines(filename, example=example, base_dir=base_dir)
    ]
