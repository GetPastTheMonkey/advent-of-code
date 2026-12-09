from collections import defaultdict

from utils import get_input_lines

neighbor_type = dict[int, set[int]]


def load_neighbors() -> neighbor_type:
    neighbors = defaultdict(set)

    for line in get_input_lines(__file__):
        left_str, rights_csv = line.split("-")
        rights_str = rights_csv.split(",")
        rights = [int(r) for r in rights_str]
        l = int(left_str)

        for r in rights:
            neighbors[l].add(r)
            neighbors[r].add(l)

    return neighbors


def get_parts() -> tuple[set[int], set[int], set[int]]:
    corners = set()
    walls = set()
    centers = set()

    for n, ns in NEIGHBORS.items():
        if len(ns) == 2:
            corners.add(n)
        elif len(ns) == 3:
            walls.add(n)
        elif len(ns) == 4:
            centers.add(n)
        else:
            raise ValueError(f"Invalid node {n}! A node cannot have {len(ns)} neighbors!")

    return corners, walls, centers


NEIGHBORS = load_neighbors()
CORNERS, WALLS, CENTERS = get_parts()
PLACED = set()  # type: set[int]


def get_free_neighbor(current: int, superset: set[int]) -> int | None:
    for n in NEIGHBORS[current]:
        if n in superset and n not in PLACED:
            PLACED.add(n)
            return n

    return None


def get_first_row() -> list[int]:
    current = next(iter(CORNERS))
    top_row = [current]
    PLACED.add(current)

    while True:
        fitting_neighbor = get_free_neighbor(current, WALLS)

        if fitting_neighbor is None:
            break

        top_row.append(fitting_neighbor)
        current = fitting_neighbor

    corner = get_free_neighbor(current, CORNERS)

    if corner:
        top_row.append(corner)
    else:
        raise ValueError("No top right corner found!")

    return top_row


def get_next_row(prev_row: list[int]) -> list[int]:
    new_row = []  # type: list[int]

    for n in prev_row:
        candidate = get_free_neighbor(n, NEIGHBORS[n])

        if candidate is None:
            raise ValueError("u wot")

        new_row.append(candidate)

    return new_row


def day6_input() -> list[list[int]]:
    curr_row = get_first_row()
    grid = [curr_row]

    while len(PLACED) < len(NEIGHBORS):
        next_row = get_next_row(curr_row)
        grid.append(next_row)
        curr_row = next_row

    return grid
