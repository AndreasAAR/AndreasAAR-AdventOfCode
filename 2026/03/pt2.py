import time

from utils import read_grid


def solve(grid: list[list[str]]) -> int:
    height = len(grid)
    # Sorted by (r, c) automatically as we scan row by row
    tree_list = [
        (r, c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch == "#"
    ]
    trees = set(tree_list)

    total = 0
    for i, (r1, c1) in enumerate(tree_list):
        for r2, c2 in tree_list[i + 1 :]:
            dr = r2 - r1
            if dr > c1:
                break  # Corner D has col = c1 - dr < 0; all later trees have >= dr

            dc = c2 - c1
            if dc <= 0:
                continue  # Only take top-right edge (dr >= 0, dc > 0) to count once

            if r2 + dc >= height:
                continue  # Corner C would fall below the bottom of the grid

            if (r1 + dc, c1 - dr) in trees and (r2 + dc, c2 - dr) in trees:
                total += 1

    return total


def _parse_grid(raw: str) -> list[list[str]]:
    return [list(line.strip()) for line in raw.strip().splitlines() if line.strip()]


if __name__ == "__main__":
    examples = [
        (
            """
            #...#
            .....
            .....
            .....
            #...#
            """,
            1,
        ),
        (
            """
            .#...
            ....#
            .....
            #....
            ...#.
            """,
            1,
        ),
        (
            """
            ..#..
            .....
            #...#
            .....
            ..#..
            """,
            1,
        ),
        (
            """
            ....#..
            .......
            #......
            .......
            ......#
            .......
            ..#....
            """,
            1,
        ),
        (
            """
            #..#..#
            .......
            .......
            #..#..#
            .......
            .......
            #..#..#
            """,
            6,
        ),
        (
            """
            ..#....
            ....#..
            .#....#
            ...#...
            #....#.
            ..#....
            ....#..
            """,
            6,
        ),
        (
            """
            #.###
            .##.#
            ##.##
            .#.#.
            .##.#
            """,
            5,
        ),
        (
            """
            #######
            #######
            #######
            #######
            #######
            #######
            #######
            """,
            196,
        ),
    ]

    for idx, (raw, expected) in enumerate(examples, 1):
        got = solve(_parse_grid(raw))
        assert got == expected, f"Example {idx}: expected {expected}, got {got}"
    print(f"All {len(examples)} examples passed!")

    grid = read_grid()
    t0 = time.perf_counter()
    answer = solve(grid)
    elapsed_ms = (time.perf_counter() - t0) * 1000
    print(f"Part 2 answer: {answer} ({elapsed_ms:.1f} ms)")
