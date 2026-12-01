import math
from collections import Counter

with open("input.txt", "r") as f:
    ids = [int(x) for x in f]


def solution01(ids):
    counter = Counter(ids)
    three_most_common = [x[0] for x in counter.most_common(3)]

    return math.prod(three_most_common)


def solution02(ids):
    counter = Counter(ids)
    three_least_common = [x[0] for x in counter.most_common()[-3:]]

    return math.prod(three_least_common)


print("—")
print(f"Solution 01: {solution01(ids)}")
print(f"Solution 02: {solution02(ids)}")
print("—")
