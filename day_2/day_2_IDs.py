# invalid id is if id[0:len(id)/2] == id[len(id)/2:]
with open("input.txt") as f:
    ranges = f.read().split(',')
    sum = 0
    for r in ranges:
        start = int(r.split('-')[0])
        end = int(r.split('-')[1])

        for n in range(start, end + 1):
            id = str(n)
            half = len(id) // 2
            if id[0:half] == id[half:]:
                print("invalid id: ", id)
                sum += n

    print("Sum of invalid ids: ", sum)
