f = open('aoc09.txt','rt')
raw_input = []
for line in f:
    raw_input += [line.strip()]
f.close()
mainboard = []
for line in raw_input:
    mainboard += [[x for x in line]]

# Expand the board to add a wall of obstructions
rows = len(mainboard)
cols = len(mainboard[0])
new_mainboard = []
new_mainboard += [['#'] * (cols + 2)]
for line in mainboard:
    new_mainboard += [['#'] + line + ['#']]
new_mainboard += [['#'] * (cols + 2)]
mainboard = new_mainboard
# Determine total number of traces possible
total_traces = 0
for row in mainboard:
    for trace in row:
        if trace != '#':
            total_traces += 1

def find_connections(mainboard):
    new_mainboard = []
    for row in mainboard:
        new_mainboard += [row[:]]

    for y, row in enumerate(mainboard):
        for x, trace in enumerate(row):
            if trace != '.':
                continue
            # Check possible connections
            # Check up
            up = mainboard[y - 1][x]
            left = mainboard[y][x - 1]
            right = mainboard[y][x + 1]
            down = mainboard[y + 1][x]
            possible_connections = 0
            if up == '.' or up == 'F' or up == '7' or up == '|':
                connect_up = True
                possible_connections += 1
            else:
                connect_up = False
            if left == '.' or left == 'F' or left == '-' or left == 'L':
                connect_left = True
                possible_connections += 1
            else:
                connect_left = False
            if down == '.' or down == '|' or down == 'J' or down == 'L':
                connect_down = True
                possible_connections += 1
            else:
                connect_down = False
            if right == '.' or right == '-' or right == '7' or right == 'J':
                connect_right = True
                possible_connections += 1
            else:
                connect_right = False
            if possible_connections == 2:
                # Now we need to figure out what we can connect
                if (connect_up and connect_down):
                    new_mainboard[y][x] = '|'
                elif(connect_up and connect_right):
                    new_mainboard[y][x] = 'L'
                elif(connect_up and connect_left):
                    new_mainboard[y][x] = 'J'
                elif (connect_left and connect_right):
                    new_mainboard[y][x] = '-'
                elif (connect_down and connect_left):
                    new_mainboard[y][x] = '7'
                elif (connect_down and connect_right):
                    new_mainboard[y][x] = 'F'
            elif possible_connections > 2:
                # Figure out of there is something it MUST be
                if (left == 'F' or left == '-' or left == 'L') and (up == '|' or up == 'F' or up == '7'):
                    new_mainboard[y][x] = 'J'
                elif (left == 'F' or left == '-' or left == 'L') and (right == '-' or right == '7' or right == 'J'):
                    new_mainboard[y][x] = '-'
                elif (left == 'F' or left == '-' or left == 'L') and (down == '|' or down == 'J' or down == 'L'):
                    new_mainboard[y][x] = '7'
                elif (up == '|' or up == 'F' or up == '7') and (down == '|' or down == 'L' or down == 'J'):
                    new_mainboard[y][x] = '|'
                elif (right == '-' or right == '7' or right == 'J') and (up == '|' or up == 'F' or up == '7'):
                    new_mainboard[y][x] = 'L'
                elif (right == '-' or right == '7' or right == 'J') and (down == '|' or down == 'J' or down == 'L'):
                    new_mainboard[y][x] = 'F'

    return new_mainboard
def calculate_print_time(mainboard):
    base_cost = {}
    base_cost['|'] = 2
    base_cost['-'] = 3
    base_cost['F'] = 5
    base_cost['7'] = 7
    base_cost['L'] = 11
    base_cost['J'] = 13
    base_cost['.'] = 0
    total_cost = 0

    for y, row in enumerate(mainboard):
        for x, trace in enumerate(row):
            if trace != '#':
                base = base_cost[trace]
                down = y - 1
                right = x - 1
                total_cost += (base * (1 + down + (1000 * right)))
    return total_cost
# Figure out what traces we can fix
new_mainboard = find_connections(mainboard)
while new_mainboard != mainboard:
    mainboard = new_mainboard
    new_mainboard = find_connections(mainboard)
# Determine how many microseconds to print
part1 = calculate_print_time(mainboard)
print('Part 1: ' + str(part1))

def run_trace(mainboard, start_pos, direction):
    up = (start_pos[0], start_pos[1] - 1)
    down = (start_pos[0], start_pos[1] + 1)
    left = (start_pos[0] - 1, start_pos[1])
    right = (start_pos[0] + 1, start_pos[1])
    trace_length = 1
    next_trace = mainboard[start_pos[1] + direction[1]][start_pos[0] + direction[0]]
    next_pos = (start_pos[0] + direction[0], start_pos[1] + direction[1])
    while next_trace != '.':
        trace_length += 1
        # current_pos = (next_pos[0] + direction[0], next_pos[1] + direction[1])
        current_pos = next_pos
        trace = mainboard[current_pos[1]][current_pos[0]]
        # Only need to change directions on the corner pieces
        if trace == 'F':
            # (-1,0) -> (0,1)
            # (0,-1) -> (1,0)
            direction = (-1 * direction[1], -1 * direction[0])
        elif trace == '7':
            # (1,0) -> (0,1)
            # (0,-1) -> (-1,0)
            direction = (direction[1], direction[0])
        elif trace == 'L':
            # (-1,0) -> (0,-1)
            # (0,1) -> (1,0)
            direction = (direction[1], direction[0])
        elif trace == 'J':
            # (1,0) -> (0,-1)
            # (0,1) -> (-1,0)
            direction = (-1 * direction[1], -1 * direction[0])
        next_trace = mainboard[current_pos[1] + direction[1]][current_pos[0] + direction[0]]
        next_pos = (current_pos[0] + direction[0], current_pos[1] + direction[1])
    if next_pos in [up, down, left, right]:
        # This tells you that connecting with next_pos would close the loop early.
        return (False, next_pos)
    return (True, (0,0))
def count_damaged(mainboard):
    damaged = 0
    for line in mainboard:
        damaged += line.count('.')
    return damaged
def make_guesses(mainboard):
    new_mainboard = mainboard[:]
    up_connections = ['7','F','|']
    down_connections = ['L','J','|']
    left_connections = ['-','F','L']
    right_connections = ['-','J','7']

    for y, row in enumerate(mainboard):
        for x, trace in enumerate(row):
            if trace == '.':
                # You already know it has more than 2 connections since it survived a pass for part 1
                trace_neighbors = 0
                up = mainboard[y - 1][x]
                down = mainboard[y + 1][x] 
                left = mainboard[y][x - 1]
                right = mainboard[y][x + 1]
                # Check confirmed connections
                if up in up_connections:
                    trace_neighbors += 1
                if down in down_connections:
                    trace_neighbors += 1
                if left in left_connections:
                    trace_neighbors += 1
                if right in right_connections:
                    trace_neighbors += 1

                if trace_neighbors == 1:
                    neighbor_dirs = [(0,-1),(0,1),(-1,0),(1,0)]
                    if mainboard[y - 1][x] == '#':
                        neighbor_dirs.remove((0,-1))
                    if mainboard[y+1][x] == '#':
                        neighbor_dirs.remove((0,1))
                    if mainboard[y][x-1] == '#':
                        neighbor_dirs.remove((-1,0))
                    if mainboard[y][x+1] == '#':
                        neighbor_dirs.remove((1,0))
                    # Now we can start to move out
                    if up in up_connections:
                        check, blocked = run_trace(mainboard, (x,y), (0,-1))
                        if not check:
                            if down not in (down_connections + ['.','#']):
                                neighbor_dirs.remove((0,1))
                            if left not in (left_connections + ['.','#']):
                                neighbor_dirs.remove((-1,0))
                            if right not in (right_connections + ['.','#']):
                                neighbor_dirs.remove((1,0))
                            neighbor_dirs.remove((0,-1))
                            neighbor_dirs.remove((blocked[0]-x, blocked[1] - y))
                            if len(neighbor_dirs) == 1:
                                direction = neighbor_dirs[0]
                                if direction == (-1,0):
                                    new_mainboard[y][x] = 'J'
                                elif direction == (1,0):
                                    new_mainboard[y][x] = 'L'
                                elif direction == (0,1):
                                    new_mainboard[y][x] = '|'
                    elif right in right_connections:
                        check, blocked = run_trace(mainboard, (x,y),(1,0))
                        if not check:
                            neighbor_dirs.remove((1,0))
                            if up not in (up_connections + ['.','#']):
                                neighbor_dirs.remove((0,-1))
                            if down not in (down_connections + ['.','#']):
                                neighbor_dirs.remove((0,1))
                            if left not in (left_connections + ['.','#']):
                                neighbor_dirs.remove((-1,0))
                            neighbor_dirs.remove((blocked[0] - x, blocked[1] - y))
                            if len(neighbor_dirs) == 1:
                                direction = neighbor_dirs[0]
                                if direction == (0,1):
                                    new_mainboard[y][x] = 'F'
                                elif direction == (-1,0):
                                    new_mainboard[y][x] = '-'
                                elif direction == (0,-1):
                                    new_mainboard[y][x] = 'L'
                    elif down in down_connections:
                        check, blocked = run_trace(mainboard, (x,y), (0,1))
                        if not check:
                            neighbor_dirs.remove((0,1))
                            if left not in (left_connections + ['.','#']):
                                neighbor_dirs.remove((-1,0))
                            if up not in (up_connections + ['.','#']):
                                neighbor_dirs.remove((0,-1))
                            if right not in (right_connections + ['.','#']):
                                neighbor_dirs.remove((1,0))
                            neighbor_dirs.remove((blocked[0] - x, blocked[1] - y))
                            if len(neighbor_dirs) == 1:
                                direction = neighbor_dirs[0]
                                if direction == (-1,0):
                                    new_mainboard[y][x] = '7'
                                elif direction == (0,-1):
                                    new_mainboard[y][x] = '|'
                                elif direction == (1,0):
                                    new_mainboard[y][x] = 'F'
                    elif left in left_connections:
                        check, blocked = run_trace(mainboard, (x,y), (-1,0))
                        if not check:
                            neighbor_dirs.remove((-1,0))
                            if up not in (up_connections + ['.','#']):
                                neighbor_dirs.remove((0,-1))
                            if right not in (right_connections + ['.','#']):
                                neighbor_dirs.remove((1,0))
                            if down not in (down_connections + ['.','#']):
                                neighbor_dirs.remove((0,1))
                            neighbor_dirs.remove((blocked[0] - x, blocked[1] - y))
                            if len(neighbor_dirs) == 1:
                                direction = neighbor_dirs[0]
                                if direction == (0,-1):
                                    new_mainboard[y][x] = 'J'
                                elif direction == (1,0):
                                    new_mainboard[y][x] = '-'
                                elif direction == (0,1):
                                    new_mainboard[y][x] = '7'

    return new_mainboard
               
while (count_damaged(mainboard) > 0):
    new_mainboard = find_connections(mainboard)
    while new_mainboard != mainboard:
        mainboard = new_mainboard
        new_mainboard = find_connections(mainboard)
    mainboard = make_guesses(mainboard)
part2 = calculate_print_time(mainboard)
print('Part 2: ' + str(part2))