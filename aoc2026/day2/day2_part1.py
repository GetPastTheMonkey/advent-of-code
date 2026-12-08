from aoc2026.day2.day2_common import day2_input, get_distances


def main():
    program = day2_input()
    pos = "r"
    distances = get_distances()
    distance = 0

    for target in program:
        distance += distances[pos][target]
        pos = target

    print(distance)


if __name__ == '__main__':
    main()
