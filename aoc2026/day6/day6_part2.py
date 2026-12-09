from aoc2026.day6.day6_common import day6_input


def rotate_clockwise(grid):
    # See: https://stackoverflow.com/a/8421412
    return list(zip(*grid[::-1]))


def get_coords(grid, i):
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] == i:
                return x, y

    raise ValueError(f"{i} not found in grid!")


def main():
    grid = day6_input()

    correct_x1, correct_y1 = 47, 30
    correct_x2, correct_y2 = 29, 59
    target_id = 2026

    rotate_count = 0

    while True:
        x1, y1 = get_coords(grid, 1)
        x2, y2 = get_coords(grid, 2)

        offset_x = correct_x1 - x1
        offset_y = correct_y1 - y1

        if (offset_x + x2, offset_y + y2) == (correct_x2, correct_y2):
            break

        grid = rotate_clockwise(grid)
        rotate_count += 1
        print(f"{rotate_count = }")

        if rotate_count >= 4:
            raise ValueError("Overrotated...")

    target_x, target_y = get_coords(grid, target_id)
    print(f"{offset_x + target_x},{offset_y + target_y}")


if __name__ == '__main__':
    main()
