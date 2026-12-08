from utils import get_input_lines


def get_trees() -> list[list[str]]:
    grid = []

    for line in get_input_lines(__file__):
        grid.append([c for c in line])

    return grid
