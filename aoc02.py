from collections import deque
f = open('aoc02.txt','rt')
raw_input = []
for line in f:
    raw_input += [line.strip()]
f.close()

def get_distance(program):
    pattern = deque(['r','o','y','g','b','v'])
    total_distance = 0
    for waypoint in program:
        # current_steps = 0
        current_steps = 1
        pattern.rotate(-1)
        while pattern[0] != waypoint:
            current_steps += 1
            pattern.rotate(-1)
        total_distance += current_steps
    return total_distance

program = [x for x in raw_input[0]]
total_distance = get_distance(program)
print('Part 1: ' + str(total_distance))

# Part 2
pattern = deque(['r','o','y','g','b','v'])
new_program = []
while len(pattern) > 0:
    current_waypoint = pattern[0]
    # Pull out the longest distances, which is our current color.  
    new_program += [x for x in program if x == current_waypoint]
    # Remove all of the current color from the rest of the program
    program = [x for x in program if x != current_waypoint]
    # If we have converted it all, great!  We are done
    if len(program) == 0:
        break
    # Remove the current color from the rotation
    pattern.popleft()
    for x in range(len(pattern)):
        # Move to the next longest 
        pattern.rotate()
        if pattern[0] in program:
            break

total_distance = get_distance(new_program)
print('Part 2: ' + str(total_distance))
