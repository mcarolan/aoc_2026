from aoc_2026.day_1 import part1, part2
from aoc_2026.utils import read_input_numbers


def test_example_part1():
    input = read_input_numbers("examples/day1.txt")
    assert part1(input) == 186276


def test_part1():
    input = read_input_numbers("inputs/day1.txt")
    assert part1(input) == 129518750


def test_example_part2():
    input = read_input_numbers("examples/day1.txt")
    assert part2(input) == 193050


def test_part2():
    input = read_input_numbers("inputs/day1.txt")
    assert part2(input) == 284756420
