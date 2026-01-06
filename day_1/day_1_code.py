# brute force 
with open('input.txt', 'r') as f:
    # initial dial position = 50
    dial = 50
    
    cnt_end = 0 # number of 0s
    cnt_during = 0 # number of 0s during rotation

    # make rotation
    for line in f:
        direction = line[0]
        turn = int(line[1:].strip()) 
        if direction == 'R':
            dial += turn
        else:
            dial -= turn 

        # handle wrapping around
        while dial > 99: 
            cnt_during += 1
            dial -= 100
        while dial < 0:
            cnt_during += 1
            dial += 100

        if dial == 0:
            cnt_end += 1

    print("part 1: ", cnt_end) 
    print("part 2: ", cnt_during) 
        
