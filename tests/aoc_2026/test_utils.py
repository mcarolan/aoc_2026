from aoc_2026.utils import read_input_numbers


def test_read_input_numbers():
    day1_example_numbers = read_input_numbers("examples/day1.txt")
    assert day1_example_numbers[0:4] == [57, 57, 55, 57]
