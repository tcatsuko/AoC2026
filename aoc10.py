import networkx as nx
import math
import heapq
f = open('aoc10.txt','rt')
raw_input = []
for line in f:
    raw_input += [line.strip()]
f.close()
#Step 1: divide up the playfield
pfs = []
current_pf = []
for line in raw_input:
    if len(line) == 0:
        pfs += [current_pf]
        current_pf = []
    current_pf += [line]
pfs += [current_pf]
# Now, find the locations of the robots and shelters 
robots = []
shelters = []
graphs = []
for pf in pfs:
    pf_robots = []
    pf_shelters = []
    pf_graphs = []
    for y, row in enumerate(pf):
        for x, cell in enumerate(row):
            if cell != '#':
                if cell == '@':
                    pf_robots += [(x, y)]
                elif cell == 'S':
                    pf_shelters += [(x,y)]
    # Now that we have the location of each robot and shelter, build up the individual graphs
    for i in range(len(pf_robots)):
        current_graph = nx.Graph()
        for y, row in enumerate(pf):
            for x, cell in enumerate(row):
                if cell != '#':
                    if (x >= pf_robots[i][0]) and (x <= pf_shelters[i][0]):
                        if pf[y-1][x] != '#':
                            current_graph.add_edge((x, y),(x, y - 1))
                        if pf[y][x + 1] != '#':
                            current_graph.add_edge((x, y),(x + 1, y))
                        if pf[y + 1][x] != '#':
                            current_graph.add_edge((x, y),(x, y + 1))
                        if pf[y][x - 1] != '#':
                            current_graph.add_edge((x, y),(x - 1, y))
        pf_graphs += [current_graph]
    robots += [pf_robots]
    shelters += [pf_shelters]
    graphs += [pf_graphs]
part1 = 1
for i, robotset in enumerate(robots):
    min_moves = 0
    for j in range(len(robotset)):
        min_moves +=  nx.shortest_path_length(graphs[i][j], robots[i][j], shelters[i][j])
    part1 *= min_moves
print('Part 1: ' + str(part1))

# For part 2, need to use A*
# Heuristic is to look at the longest remaining path of the remaining robots
# Do not visit where we have already visited looking at the total state of all playfields
# First, need to build a map of longest remaining distances for each item in each playfield
distancemap = []
for i, pf in enumerate(pfs):
    pf_robots = robots[i]
    pf_shelters = shelters[i]
    pf_graphs = graphs[i]
    pf_distancemap = []
    for y, row in enumerate(pf):
        current_row_dm = []
        for x, cell in enumerate(row):
            if cell == '#':
                current_row_dm += [-math.inf]
            else:
                for j in range(len(pf_robots)):
                    if (x, y) == pf_shelters[j]:
                        current_row_dm += [0]
                    elif x >= pf_robots[j][0] and x <= pf_shelters[j][0]:
                        current_row_dm += [nx.shortest_path_length(pf_graphs[j], pf_shelters[j], (x, y))]
        pf_distancemap += [current_row_dm]
    distancemap += [pf_distancemap]                

# Now the fun part - implement A*.  Somehow.
def check_positions(robots, shelters):
    for i, robot in enumerate(robots):
        if robot != shelters[i]:
            return False
    return True
def calculate_costs(robots, distancemap):
    up_cost = []
    down_cost = []
    left_cost = []
    right_cost = []
    for robot in robots:
        x = robot[0]
        y = robot[1]
        r_up_cost = distancemap[y - 1][x]
        r_down_cost = distancemap[y + 1][x]
        r_left_cost = distancemap[y][x - 1]
        r_right_cost = distancemap[y][x + 1]
        if r_up_cost == -math.inf:
            r_up_cost = distancemap[y][x]
        if r_down_cost == -math.inf:
            r_down_cost = distancemap[y][x]
        if r_left_cost == -math.inf:
            r_left_cost = distancemap[y][x]
        if r_right_cost == -math.inf:
            r_right_cost = distancemap[y][x]
        up_cost += [r_up_cost]
        down_cost += [r_down_cost]
        left_cost += [r_left_cost]
        right_cost += [r_right_cost]
    return [max(up_cost), max(down_cost), max(left_cost), max(right_cost)]
def move_robots(pf, robots, move):
    new_robots = []
    for robot in robots:
        dx = move[0]
        dy = move[1]
        if pf[robot[1] + dy][robot[0] + dx] != '#':
            new_robots += [(robot[0] + dx, robot[1] + dy)]
        else:
            new_robots += [robot]
    return new_robots

part2 = 1

for i, pf in enumerate(pfs):
    visited_points = set()
    total_moves = 0
    pf_robots = robots[i]
    pf_shelters = shelters[i]
    pf_dm = distancemap[i]
    robot_positions = pf_robots[:]
    up_cost, down_cost, left_cost, right_cost = calculate_costs(robot_positions, pf_dm)
    up_positions = move_robots(pf, robot_positions, (0,-1))
    down_positions = move_robots(pf, robot_positions, (0, 1))
    left_positions = move_robots(pf, robot_positions, (-1,0))
    right_positions = move_robots(pf, robot_positions, (1,0))
    move_queue = [(up_cost, total_moves + 1, tuple(up_positions)),
                  (down_cost, total_moves + 1, tuple(down_positions)),
                  (left_cost, total_moves + 1, tuple(left_positions)),
                  (right_cost, total_moves + 1, tuple(right_positions))]
    visited_points.add(tuple(robot_positions))
    while check_positions(robot_positions, pf_shelters) == False:
        move_queue = sorted(move_queue, key = lambda x: x[0] + x[1])
        dummy, total_moves, robot_positions = move_queue.pop(0)
        while robot_positions in visited_points:
            dummy, total_moves, robot_positions = move_queue.pop(0)
        visited_points.add(robot_positions)
        up_cost, down_cost, left_cost, right_cost = calculate_costs(robot_positions, pf_dm)
        up_positions = move_robots(pf, robot_positions, (0,-1))
        down_positions = move_robots(pf, robot_positions, (0, 1))
        left_positions = move_robots(pf, robot_positions, (-1,0))
        right_positions = move_robots(pf, robot_positions, (1,0))
        if tuple(up_positions) not in visited_points:
            move_queue += [(up_cost, total_moves + 1, tuple(up_positions))]
        if tuple(down_positions) not in visited_points:
            move_queue += [(down_cost, total_moves + 1, tuple(down_positions))]
        if tuple(left_positions) not in visited_points:
            move_queue += [(left_cost, total_moves + 1, tuple(left_positions))]
        if tuple(right_positions) not in visited_points:
            move_queue += [(right_cost, total_moves + 1, tuple(right_positions))]
    part2 *= total_moves
print('Part 2: ' + str(part2))