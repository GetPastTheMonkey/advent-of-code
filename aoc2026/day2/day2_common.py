from collections import defaultdict

from utils import get_input_lines


def day2_input() -> str:
    for line in get_input_lines(__file__):
        return line


def get_distances() -> dict[str, dict[str, int]]:
    pattern = "roygbv"
    distances = defaultdict(dict)

    for start_idx in range(len(pattern)):
        for end_idx in range(len(pattern)):
            start = pattern[start_idx]
            end = pattern[end_idx]

            if start_idx < end_idx:
                distances[start][end] = end_idx - start_idx
            else:
                distances[start][end] = end_idx - start_idx + len(pattern)

    return distances
