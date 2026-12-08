from aoc2026.day2.day2_common import day2_input, get_distances

LONGEST = "rvbgyo"


def main():
    program = day2_input()
    distances = get_distances()
    distance = 0
    last_letter = None

    for letter in LONGEST:
        num = program.count(letter)

        if num == 0:
            continue

        if last_letter is not None and last_letter != letter:
            distance += distances[last_letter][letter]
            num -= 1

        distance += num * len(LONGEST)
        last_letter = letter

    print(distance)


if __name__ == '__main__':
    main()
