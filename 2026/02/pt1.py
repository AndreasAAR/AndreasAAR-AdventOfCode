from utils import read_text

COLORS = {c: i for i, c in enumerate("roygbv")}


def solve(program: str) -> int:
    total = 0
    cur = COLORS["r"]
    for ch in program:
        nxt = COLORS[ch]
        total += (nxt - cur) % 6 or 6
        cur = nxt
    return total


if __name__ == "__main__":
    examples = [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ]
    for prog, expected in examples:
        got = solve(prog)
        assert got == expected, f"{prog}: expected {expected}, got {got}"
        print(f"Example {prog}: {got}")

    program = read_text()
    print(f"Part 1 answer: {solve(program)}")
