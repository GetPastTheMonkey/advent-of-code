from aoc2026.day6.day6_common import day6_input


def main():
    grid = day6_input()
    h = len(grid)
    w = len(grid[0])
    print(h, w)
    print(grid[h // 2][w // 2])


if __name__ == '__main__':
    main()
