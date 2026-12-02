import math
from collections import Counter

from utils import read_ints


def solve(ids: list[int], top_n: int = 3) -> int:
    counts = Counter(ids)
    top_ids = [item_id for item_id, _ in counts.most_common(top_n)]
    return math.prod(top_ids)


if __name__ == "__main__":
    example_answer = solve(read_ints(example=True))
    assert example_answer == 186276, f"Expected 186276, got {example_answer}"
    print(f"Example: {example_answer}")

    ids = read_ints()
    counts = Counter(ids)
    print(f"Top 3 (id, count): {counts.most_common(3)}")
    print(f"Part 1 answer: {solve(ids)}")
