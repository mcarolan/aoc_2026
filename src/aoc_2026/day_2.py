from collections import Counter
from enum import Enum
from typing import Generator


class Waypoint(Enum):
    RED = 0
    ORANGE = 1
    YELLOW = 2
    GREEN = 3
    BLUE = 4
    VIOLET = 5


instruction_to_waypoint = {
    "r": Waypoint.RED,
    "o": Waypoint.ORANGE,
    "y": Waypoint.YELLOW,
    "g": Waypoint.GREEN,
    "b": Waypoint.BLUE,
    "v": Waypoint.VIOLET,
}


def distance_between(current_position: Waypoint, destination: Waypoint) -> int:
    diff = destination.value - current_position.value

    if diff <= 0:
        return len(Waypoint) + diff
    else:
        return diff


def part1(program: str) -> int:
    position = Waypoint.RED
    total = 0

    for instruction in program:
        if instruction.isspace():
            continue
        destination = instruction_to_waypoint[instruction]
        total += distance_between(position, destination)
        position = destination

    return total


def expensive_travel_order(position: Waypoint) -> Generator[Waypoint]:
    for i in range(0, len(Waypoint)):
        waypoint = Waypoint((position.value - i) % len(Waypoint))
        yield waypoint


def part2(program: str) -> int:
    waypoints = map(instruction_to_waypoint.get, program.strip())
    counter = Counter(waypoints)
    position = Waypoint.RED
    total = 0

    while counter.total() > 0:
        destination = next(
            x for x in expensive_travel_order(position) if counter[x] > 0
        )
        total += distance_between(position, destination)
        counter[destination] -= 1
        position = destination

    return total
