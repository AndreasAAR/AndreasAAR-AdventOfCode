# Advent of Code — Agent Instructions

## Core Rule: No External Solutions or Spoilers

- **NEVER** search for, read, or reference Advent of Code solutions, hints, walkthroughs, or discussions from external sources — including **Reddit (`r/adventofcode`)**, GitHub solution repos, blogs, forums, or web search results about specific AoC puzzles.
- The **only** external site you may access for AoC puzzles is **`https://adventofcode.com`** directly (to read the official problem statement, fetch the user's personal puzzle input, and submit answers via `utils/`).
- Derive every solution strictly from the official problem statement and first-principles computer science, math, and Python reasoning.

## Collaboration & Learning Style

- **Learning comes first.** Before writing solution code for any new part, discuss the problem, approach, data structures, and complexity trade-offs together with the user.
- Explain *why* an approach works (and when simpler vs. more advanced structures are worth it) using concrete examples from the puzzle.
- Verify every solution against the puzzle's official examples with `assert` before running on `data.txt` or submitting.
- Double-check edge cases (e.g., ties, wrap-around, empty inputs) before submitting an answer.

## Repository Conventions (2026+)

- **Language:** Python 3.11+ (standard library preferred).
- **Layout:** Each day lives in `YYYY/DD/` (e.g., `2026/02/`) with:
  - `example.txt` — example input from the puzzle
  - `data.txt` — personal puzzle input
  - `pt1.py`, `pt2.py` — solutions for Part 1 and Part 2
- **Shared utilities (`utils/`):**
  - `from utils import read_text, read_lines, read_ints, read_blocks, read_grid` — automatically resolves `data.txt` or `example.txt` relative to the calling day script.
  - `python utils/fetch.py <year> <day>` — downloads and caches `data.txt` (creates `YYYY/DD/` and `example.txt`).
  - `python utils/submit.py <year> <day> <part> <answer>` — submits an answer and prints AoC's response.
- **Secrets:** `AOC_SESSION` is stored in `.env` at the repo root. Never commit `.env` or print the session cookie in logs/outputs.
