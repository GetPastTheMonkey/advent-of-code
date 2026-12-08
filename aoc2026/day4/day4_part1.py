from aoc2026.day4.day4_common import day4_lines, find_shortest_prefix_length


def main():
    s = 0

    for line in day4_lines():
        s += find_shortest_prefix_length(line)

    print(s)


if __name__ == '__main__':
    main()
