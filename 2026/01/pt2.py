import heapq
import math
from collections import Counter

from utils import read_ints


def solve(ids: list[int], bottom_n: int = 3) -> int:
    counts = Counter(ids)
    least_common = heapq.nsmallest(bottom_n, counts.items(), key=lambda pair: pair[1])
    return math.prod(item_id for item_id, _ in least_common)


if __name__ == "__main__":
    example_answer = solve(read_ints(example=True))
    assert example_answer == 193050, f"Expected 193050, got {example_answer}"
    print(f"Example: {example_answer}")

    ids = read_ints()
    counts = Counter(ids)
    bottom = heapq.nsmallest(5, counts.items(), key=lambda pair: pair[1])
    print(f"Bottom 5 (id, count): {bottom}")
    print(f"Part 2 answer: {solve(ids)}")
