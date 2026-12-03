from utils import read_grid


def solve(grid: list[list[str]]) -> int:
    height = len(grid)
    trees: set[tuple[int, int]] = set()
    row_trees: list[list[int]] = []

    for r, row in enumerate(grid):
        cols = [c for c, ch in enumerate(row) if ch == "#"]
        row_trees.append(cols)
        for c in cols:
            trees.add((r, c))

    total = 0
    for r, cols in enumerate(row_trees):
        max_d = height - 1 - r  # bottom row r + d must stay < height
        if max_d <= 0 or len(cols) < 2:
            continue

        for i, c1 in enumerate(cols):
            for c2 in cols[i + 1 :]:
                d = c2 - c1
                if d > max_d:
                    break  # cols is sorted, so all later c2 are also out of bounds
                if (r + d, c1) in trees and (r + d, c2) in trees:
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
            .#..#
            .....
            .....
            .#..#
            .....
            """,
            1,
        ),
        (
            """
            #.###
            .##.#
            ##.##
            .#.#.
            .##.#
            """,
            1,
        ),
        (
            """
            #..#
            .##.
            .##.
            #..#
            """,
            2,
        ),
        (
            """
            #...#..
            .......
            ..#...#
            .......
            #...#..
            .......
            ..#...#
            """,
            2,
        ),
        (
            """
            #.#.#
            .....
            #.#.#
            .....
            #.#.#
            """,
            5,
        ),
        (
            """
            #####
            #####
            #####
            #####
            #####
            """,
            30,
        ),
    ]

    for idx, (raw, expected) in enumerate(examples, 1):
        got = solve(_parse_grid(raw))
        assert got == expected, f"Example {idx}: expected {expected}, got {got}"
    print(f"All {len(examples)} examples passed!")

    grid = read_grid()
    print(f"Part 1 answer: {solve(grid)}")
