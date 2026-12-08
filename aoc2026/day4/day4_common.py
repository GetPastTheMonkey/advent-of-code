from utils import get_input_lines


def day4_lines():
    lines = []

    for line in get_input_lines(__file__):
        lines.append(line)

    return lines


def find_shortest_prefix_length(line: str) -> int:
    for length in range(1, len(line) + 1):
        candidate = list(line[:length])
        correct = True

        for block_start in range(length, len(line), length):
            for offset in range(min(length, len(line) - block_start)):
                if line[block_start + offset] != candidate[offset] and line[block_start + offset] != "?":
                    # There is a mismatch, and it is not due to the broken barcode!
                    # Maybe the candidate is broken?
                    if candidate[offset] == "?":
                        # If the candidate is broken, set it so it is correct for now
                        candidate[offset] = line[block_start + offset]
                    else:
                        # Nothing we can do now, this candidate is not correct...
                        correct = False
                        break

            if not correct:
                break

        if correct:
            return length
