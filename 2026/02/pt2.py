from collections import Counter

from pt1 import solve as travel_distance
from utils import read_text

REVERSE_RAINBOW = "rvbgyo"


def solve(program: str) -> int:
    counts = Counter(program)
    rearranged = "".join(color * counts[color] for color in REVERSE_RAINBOW)
    return travel_distance(rearranged)


if __name__ == "__main__":
    examples = [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ]
    for prog, expected in examples:
        got = solve(prog)
        assert got == expected, f"{prog}: expected {expected}, got {got}"
        print(f"Example {prog}: {got}")

    program = read_text()
    print(f"Part 2 answer: {solve(program)}")
