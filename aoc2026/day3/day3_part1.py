from aoc2026.day3.day3_common import get_trees


def main():
    grid = get_trees()
    h = len(grid)
    w = len(grid[0])
    count = 0

    for y in range(h - 1):
        for x in range(w - 1):
            if grid[y][x] == "#":
                max_size = min(h - y, w - x)
                for s in range(1, max_size):
                    if grid[y][x + s] == grid[y + s][x] == grid[y + s][x + s] == "#":
                        count += 1
    print(count)


if __name__ == '__main__':
    main()
