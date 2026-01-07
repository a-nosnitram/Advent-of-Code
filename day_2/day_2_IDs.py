def is_repeating_pattern(id):
    for size in range(1, len(id)//2 + 1):
        if len(id) % size == 0:
            pattern = id[0:size]
            patterned = pattern * (len(id) // size)
            if patterned == id:
                return True
    return False


with open("input.txt") as f:
    ranges = f.read().split(',')
    sum1 = 0
    sum2 = 0
    for r in ranges:
        start = int(r.split('-')[0])
        end = int(r.split('-')[1])

        for n in range(start, end + 1):
            id = str(n)
            half = len(id) // 2
            if id[0:half] == id[half:]:
                sum1 += n
            if is_repeating_pattern(id):
                # print(id)
                sum2 += n

    print("Sum of invalid ids 1: ", sum1)
    print("Sum of invalid ids 2:", sum2)
