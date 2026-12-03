# AndreasAAR-AdventOfCode 🎅

## 🤖 Approach (2026 and forward)

Starting in **2026**, I'm solving Advent of Code using **agentic coding** as a learning and pair-programming partner — with strict guardrails defined in [AGENTS.md](AGENTS.md):

- **No searching AoC sites, Reddit, or solution repos:** The agent is instructed to never look up Advent of Code solutions, walkthroughs, or hints (only `adventofcode.com` itself is accessed for official problem text, personal inputs, and answer submission).
- **First principles & CS theory:** Every puzzle is approached by discussing the problem, data structures, algorithms, and complexity trade-offs together before writing code — focusing on understanding *why* a solution works.

### Shared Utilities (`utils/`)
A lightweight standard-library-only `utils/` package lives at the repo root:
- `utils/input.py` — `read_text`, `read_lines`, `read_ints`, `read_blocks`, `read_grid` (auto-resolves `data.txt` / `example.txt` next to the calling day script)
- `utils/fetch.py` — `python utils/fetch.py <year> <day>` to download and cache puzzle input
- `utils/submit.py` — `python utils/submit.py <year> <day> <part> <answer>` to submit answers directly

---

## 2026
Written in Python 🐍 — https://adventofcode.com/2026/

- ⚡ **Goal:** Finish Advent of Code 2026 successfully to unlock **Raichu (#026)** on my [personal Pokédex](https://andreasaar.github.io/MyWebpage/pokedex/)!

| Day | Puzzle | Part 1 | Part 2 | Notes / Concepts |
|---|---|---|---|---|
| 01 | Dusty Shed | [pt1.py](2026/01/pt1.py) ⭐ | [pt2.py](2026/01/pt2.py) ⭐ | `Counter`, heaps (`heapq.nsmallest`), top/bottom-`k` complexity |
| 02 | Fulminating Farmland | [pt1.py](2026/02/pt1.py) ⭐ | [pt2.py](2026/02/pt2.py) ⭐ | Modular arithmetic, telescoping sums, greedy reverse-cycle ordering |
| 03 | Foggy Forest | [pt1.py](2026/03/pt1.py) ⭐ | [pt2.py](2026/03/pt2.py) ⭐ | Sparse coordinate sets, 90° integer vector rotation, geometric bounds pruning |

---

## 2024
Written in Python 🐍 — https://adventofcode.com/2024/

<details>
  <summary>Click to expand! (Days 1–7)</summary>

- [x] Day 01 — [pt1.py](2024/01/pt1.py), [pt2.py](2024/01/pt2.py)
- [x] Day 02 — [pt1.py](2024/02/pt1.py), [pt2.py](2024/02/pt2.py)
- [x] Day 03 — [pt1.py](2024/03/pt1.py), [pt2.py](2024/03/pt2.py)
- [x] Day 04 — [pt1.py](2024/04/pt1.py), [pt2.py](2024/04/pt2.py)
- [x] Day 05 — [pt1.py](2024/05/pt1.py), [pt2.py](2024/05/pt2.py)
- [x] Day 06 — [pt1.py](2024/06/pt1.py), [pt2.py](2024/06/pt2.py)
- [x] Day 07 (in `2024/06 copy/`) — [pt1.py](2024/06%20copy/pt1.py), [pt2.py](2024/06%20copy/pt2.py)

</details>

---

## 2023
Scala setup (`sbt`) — https://adventofcode.com/2023/

<details>
  <summary>Click to expand!</summary>

- Scala starter project in [`2023/adventofcodescala/`](2023/adventofcodescala/)

</details>

---

## 2021
My third Advent of Code, written in Python 🐍 — https://adventofcode.com/2021/

<details>
  <summary>Click to expand! 🐌</summary>

### OBS! Most of the code was written in an external notebook program
I did days 1–16 this period.

Files in repo:
- Day 01 — [star2.py](2021/01/star2.py)
- Day 02 — [solution.py](2021/02/solution.py)

</details>

---

## 2020
My second Advent of Code, written in Python 🐍 — https://adventofcode.com/2020/

<details>
  <summary>Click to expand! 🐌</summary>

### OBS! Most of the code was written in an external notebook program
### Goal = 15 days

- [x] 1.1 🚢 ([day1pt1.py](2020/Python/Code/day1pt1.py))
- [x] 1.2 🌴 ([day1pt2.py](2020/Python/Code/day1pt2.py))
- [x] 2.1 ☃️ ([Day2pt1.py](2020/Python/Code/Day2pt1.py))
- [x] 2.2 ❄️ ([Day2pt2_1.py](2020/Python/Code/Day2pt2_1.py))
- [x] 3.1 🛷 ([Day3pt1.py](2020/Python/Code/Day3pt1.py))
- [x] 3.2 🌲 ([Day3pt2.py](2020/Python/Code/Day3pt2.py))
- [x] 4.1 🔎 ([Day4pt1.py](2020/Python/Code/Day4pt1.py))
- [x] 4.2 🔬 ([Day4pt2.py](2020/Python/Code/Day4pt2.py))
- [x] 5.1 ✈️ :ticket: ([Day5pt1.py](2020/Python/Code/Day5pt1.py))
- [x] 5.2 🛩️ :ticket: ([Day5pt2.py](2020/Python/Code/Day5pt2.py))
- [x] 6.1 :clipboard: ([Day6pt1.py](2020/Python/Code/Day6pt1.py))
- [x] 6.2 :chart_with_upwards_trend: ([Day6pt2.py](2020/Python/Code/Day6pt2.py))
- [x] 7.1 ([Day7pt1.py](2020/Python/Code/Day7pt1.py))

</details>

---

## 2019
My first Advent of Code, written in Python 🐍

<details>
  <summary>Click to expand! 🐌</summary>

### OBS! Most of the code was written in an external notebook program
### Goal = 15 days

- [x] 1
- [x] 1.2
- [x] 2.1
- [x] 2.2
- [x] 3.1
- [x] 3.2

</details>
