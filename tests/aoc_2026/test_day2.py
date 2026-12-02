from aoc_2026.day_2 import (
    Waypoint,
    distance_between,
    expensive_travel_order,
    part1,
    part2,
)
from aoc_2026.utils import read_input_lines


def test_distance_between_red_orange():
    assert distance_between(Waypoint.RED, Waypoint.ORANGE) == 1


def test_distance_between_orange_blue():
    assert distance_between(Waypoint.ORANGE, Waypoint.BLUE) == 3


def test_distance_between_blue_blue():
    assert distance_between(Waypoint.BLUE, Waypoint.BLUE) == 6


def test_distance_between_violet_blue():
    assert distance_between(Waypoint.VIOLET, Waypoint.BLUE) == 5


def test_example1_program_part1():
    assert part1("obbvb") == 16


def test_example2_program_part1():
    assert part1("roygbv") == 11


def test_example3_program_part1():
    assert part1("vbgyor") == 30


def test_example4_program_part1():
    assert part1("vvvvvv") == 35


def test_part1():
    input = read_input_lines("inputs/day2.txt")[0]
    assert part1(input) == 3415


def test_example1_program_part2():
    assert part2("rybryb") == 32


def test_example2_program_part2():
    assert part2("vrvbvg") == 33


def test_example3_program_part2():
    assert part2("groovyyoyo") == 55


def test_example4_program_part2():
    assert part2("roygbvroygbvroygbv") == 103


def test_part2():
    input = read_input_lines("inputs/day2.txt")[0]
    assert part2(input) == 5467


def test_expensive_travel_order_red():
    assert list(expensive_travel_order(Waypoint.RED)) == [
        Waypoint.RED,
        Waypoint.VIOLET,
        Waypoint.BLUE,
        Waypoint.GREEN,
        Waypoint.YELLOW,
        Waypoint.ORANGE,
    ]


def test_expensive_travel_order_green():
    assert list(expensive_travel_order(Waypoint.GREEN)) == [
        Waypoint.GREEN,
        Waypoint.YELLOW,
        Waypoint.ORANGE,
        Waypoint.RED,
        Waypoint.VIOLET,
        Waypoint.BLUE,
    ]
