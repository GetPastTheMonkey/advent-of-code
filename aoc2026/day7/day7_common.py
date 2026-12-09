from z3 import Solver, Real

from utils import get_input_lines


def get_variables(name: str, variables: dict[str, tuple]) -> tuple:
    if name not in variables:
        variables[name] = (
            Real(name + "-x"),
            Real(name + "-y"),
        )

    return variables[name]


def day7_solve(*, part_1: bool) -> str:
    solver = Solver()
    variables = dict()

    for line in get_input_lines(__file__):
        parts = line.split(" ")
        name = parts[0]
        name_x, name_y = get_variables(name, variables)

        if len(parts) == 4:
            known_coords_str = parts[3].split(",")
            known_x, known_y = map(int, known_coords_str)
            solver.add(name_x == known_x)
            solver.add(name_y == known_y)
        elif len(parts) == 5:
            offset_str = parts[2].split(",")
            offset_x, offset_y = map(int, offset_str)
            other_x, other_y = get_variables(parts[4], variables)
            solver.add(name_x == other_x + offset_x)
            solver.add(name_y == other_y + offset_y)
        elif len(parts) == 6:
            a_x, a_y = get_variables(parts[3], variables)
            b_x, b_y = get_variables(parts[5], variables)
            solver.add(a_x + b_x == 2 * name_x)
            solver.add(a_y + b_y == 2 * name_y)
        else:
            raise ValueError(f"Unknown format: {line}")

    solver.check()
    model = solver.model()

    lookup = "SHOVEL" if part_1 else "X"
    x = model[Real(lookup + "-x")]
    y = model[Real(lookup + "-y")]

    return f"{x},{y}"
