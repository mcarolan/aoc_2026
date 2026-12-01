from collections import Counter
from math import prod


def part1(numbers: list[int]) -> int:
    counter = Counter(numbers)
    return prod(dict(counter.most_common(3)).keys())


def part2(numbers: list[int]) -> int:
    counter = Counter(numbers)
    return prod(dict(counter.most_common()[-3:]).keys())
