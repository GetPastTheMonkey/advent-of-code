import itertools
import math
from collections import defaultdict

from utils import get_input_lines


def day1_solve(*, part_1: bool) -> int:
    counter = defaultdict(int)

    for line in get_input_lines(__file__):
        counter[int(line)] += 1

    sorted_counter = sorted(counter.items(), key=lambda item: item[1], reverse=part_1)
    values = (item[0] for item in sorted_counter)
    top3 = itertools.islice(values, 3)
    return math.prod(top3)
