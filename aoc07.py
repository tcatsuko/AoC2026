import z3

f = open('aoc07.txt','rt')
raw_input = []
for line in f:
    raw_input += [line.strip()]
f.close()

global_coords = dict()

def get_z3(node):
    if node not in global_coords:
        global_coords[node] = (z3.Real(f'{node}_x'), z3.Real(f'{node}_y'))
    return global_coords[node]

solver = z3.Solver()


# Start to parse the input
for line in raw_input:
    # Check what type of instruction
    if 'is at' in line:
        node, coords_raw = line.split(' is at ')
        coords = coords_raw.split(',')
        z3_node = get_z3(node)
        x_coord = int(coords[0])
        y_coord = int(coords[1])
        solver.add(z3_node[0] == x_coord)
        solver.add(z3_node[1] == y_coord)
    elif 'from' in line:
        split_line = line.split(' ')
        node = split_line[0]
        x_dist, y_dist = [int(x) for x in split_line[2].split(',')]
        source_node = split_line[4]
        z3_node = get_z3(node)
        z3_source_node = get_z3(source_node)
        solver.add(z3_node[0] == z3_source_node[0] + x_dist)
        solver.add(z3_node[1] == z3_source_node[1] + y_dist)
    elif 'between' in line:
        split_line = line.split(' ')
        node = split_line[0]
        start = split_line[3]
        end = split_line[5]
        z3_node = get_z3(node)
        z3_start = get_z3(start)
        z3_end = get_z3(end)
        solver.add(z3_node[0] == ((z3_start[0] + z3_end[0])/ 2))
        solver.add(z3_node[1] == ((z3_start[1] + z3_end[1]) / 2))
# Check that this can actually be solved, that everything is satisfied
assert solver.check() == z3.sat

# Create the model
model = solver.model()

# Part 1: find the coordinates for SHOVEL
z3_shovel = get_z3('SHOVEL')
part1 = (model.evaluate(z3_shovel[0]), model.evaluate(z3_shovel[1]))
print('Part 1: ' + str(part1[0]) + ',' + str(part1[1]))

# Part 2
# Our model is created, now just find coordinates for X
z3_x = get_z3('X')
part2 = (model.evaluate(z3_x[0]), model.evaluate(z3_x[1]))
print('Part 2: ' + str(part2[0]) + ',' + str(part2[1]))