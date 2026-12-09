from aoc2026.day5.buttons import Button, str_to_button
from utils import get_input_lines



def day5_input() -> list[Button]:
    buttons = []

    for line in get_input_lines(__file__):
        for part in line.split(" "):
            buttons.append(str_to_button(part))

    return buttons


def day5_solve(*, part_1: bool) -> int:
    buttons = day5_input()
    values = {0}
    presses = 0

    while True:
        new_values = set(values)

        for v in values:
            for b in buttons:
                new_v = b.press(v)

                if 0 <= new_v <= 9999:
                    new_values.add(b.press(v))

        if len(values) == len(new_values):
            # Stop condition for part 2 -> Not growing anymore
            break

        values = new_values
        presses += 1

        if part_1 and presses == 3:
            # Stop condition for part 1 -> After 3 button presses
            break

    return sum(values)
