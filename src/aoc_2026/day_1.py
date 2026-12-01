from aoc_2026.utils import read_input_numbers
from functools import reduce
from operator import mul

def count_occurances(numbers: list[int]) -> list[int]:
    result: dict[int, int] = {}

    for n in numbers:
        if not n in result:
            result[n] = 0
        result[n] += 1

    sorted_result = list(sorted(result.items(), key=lambda i: i[1]))
    return [i[0] for i in sorted_result]

def part1(numbers: list[int]) -> int:
    occurances = count_occurances(numbers)
    most_common = occurances[len(occurances) - 3 :]
    return reduce(mul, most_common, 1)

def part2(numbers: list[int]) -> int:
    occurances = count_occurances(numbers)
    least_common = occurances[0:3]
    return reduce(mul, least_common, 1)
