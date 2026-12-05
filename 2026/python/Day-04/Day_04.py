with open("input.txt", "r") as f:
    input_data = [x.strip() for x in f]


def solution(input_data, flatten=False):

    if flatten:
        barcodes = ["".join(input_data)]
    else:
        barcodes = input_data[:]

    total_cost = 0

    for barcode in barcodes:
        instruction_length = 0

        while True:  # We'll just rely on break
            instruction_length = instruction_length + 1

            chunks = [
                barcode[i : i + instruction_length]
                for i in range(0, len(barcode), instruction_length)
            ]

            valid = True

            for pos in range(instruction_length):
                first_c = None

                for chunk in chunks:
                    if pos > len(chunk) - 1:
                        break

                    curr_c = chunk[pos]

                    if curr_c == "?":
                        continue

                    if first_c == None:
                        first_c = curr_c
                        continue

                    if curr_c != first_c:
                        valid = False
                        break

                if not valid:
                    break

            if valid:
                total_cost = total_cost + instruction_length
                break

    return total_cost


print("—")
print(f"Solution 01: {solution(input_data, False)}")
print(f"Solution 02: {solution(input_data, True)}")
print("—")
