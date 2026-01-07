
# brute force
from pathlib import Path


def find_code(filename):
    with open(filename, 'r') as f:
        print("\n >>> ", filename)
        # initial dial position = 50
        dial = 50

        cnt_end = 0  # number of 0s
        cnt_during = 0  # number of 0s during rotation

        # make rotation
        for line in f:
            direction = line[0]
            turn = int(line[1:].strip())

            # for when starting point is 0
            prev_dial = dial

            if direction == 'R':
                dial += turn
            else:
                dial -= turn

            # handle wrapping around
            passed_r = False
            passed_l = False
            while dial > 99:
                passed_r = True
                cnt_during += 1
                dial -= 100
            while dial < 0:
                passed_l = True
                cnt_during += 1
                dial += 100

            lands = False
            if dial == 0:
                lands = True
                cnt_end += 1

            if (passed_r and lands) or (prev_dial == 0 and passed_l):
                cnt_during -= 1  # avoid double counting

        print("part 1: ", cnt_end)
        print("part 2: ", cnt_end + cnt_during)


path = "."
test_files = [f for f in Path(path).rglob("*.txt")]
for file in test_files:
    find_code(file)
