from collections import Counter

pattern = "roygbv"


with open("input.txt", "r") as f:
    program = f.read().strip()


def solution(program, rearrange=False):

    if rearrange:
        longest_order = "rvbgyo"
        occurrences = Counter(program)

        rearranged = ""

        for c in longest_order:
            rearranged = rearranged + occurrences[c] * c

        program = rearranged

    distance = 0

    for target in program:
        distance = distance + 1

        while pattern[distance % len(pattern)] != target:
            distance = distance + 1

    return distance


print("—")
print(f"Solution 01: {solution(program)}")
print(f"Solution 02: {solution(program, True)}")
print("—")
