from aoc2026.day3.day3_common import get_trees

TREE = "#"


def main():
    grid = get_trees()
    h = len(grid)
    w = len(grid[0])
    count = 0

    """
    Corner layout:
    1 -- 2
    |    |
    |    |
    3 -- 4
    """

    for y in range(h - 1):
        for x in range(w - 1):
            if grid[y][x] == TREE:                                                                  # corner 1
                for dy in range(h - y):
                    for dx in range(1, w - x):
                        try:
                            if grid[y + dy][x + dx] == TREE:                                        # corner 2
                                if x >= dy and grid[y + dx][x - dy] == TREE:                        # corner 3
                                    if (x + dx) >= dy and grid[y + dx + dy][x + dx - dy] == TREE:   # corner 4
                                        count += 1
                        except IndexError:
                            pass
    print(count)


if __name__ == '__main__':
    main()
