with open("input.txt", "r") as f:
    trees_map = [x.strip() for x in f]


def trees_to_set(trees_map):
    trees_set = set()
    for y1, line in enumerate(trees_map):
        for x1, c in enumerate(line):
            if c == "#":
                trees_set.add((x1, y1))
    return trees_set


def solution(trees_map, allowAnyRotation=False):

    trees_set = trees_to_set(trees_map)

    squares = 0

    for x1, y1 in trees_set:
        for x2, y2 in trees_set:
            if (x1, y1) == (x2, y2):
                continue

            # only look "forward" to not count a square more than once
            if x2 <= x1:
                continue

            if allowAnyRotation:
                if y2 < y1:
                    continue
            else:
                if y2 != y1:
                    continue

            dx = x2 - x1
            dy = y2 - y1

            isSquare = True

            for _ in range(3):
                dx, dy = (-dy, dx)  # Rotate

                x2 = x2 + dx
                y2 = y2 + dy

                if not (x2, y2) in trees_set:
                    isSquare = False
                    break

            if isSquare:
                squares = squares + 1

    return squares


print("—")
print(f"Solution 01: {solution(trees_map)}")
print(f"Solution 02: {solution(trees_map, True)}")
print("—")
