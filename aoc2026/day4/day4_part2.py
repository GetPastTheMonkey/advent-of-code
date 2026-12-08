from aoc2026.day4.day4_common import day4_lines, find_shortest_prefix_length


def main():
    barcode = "".join(day4_lines())
    length = find_shortest_prefix_length(barcode)
    print(length)


if __name__ == '__main__':
    main()
