
f = open('aoc03.txt','rt')
raw_input = []
for line in f:
    raw_input += [[x for x in line.strip()]]
f.close()
rows = len(raw_input)
cols = len(raw_input[0])

# Build a set of all of the trees
trees = set()
# Refactor part 1
for row in range(rows):
    for col in range(cols):
        if raw_input[row][col] == '#':
            trees.add((col, row))

# Now the logic for part 1
squares = 0
for tree in trees:
    bls = [x for x in trees if (x[0] == tree[0] and x[1] > tree[1])]
    for bl in bls:
        length = bl[1] - tree[1]
        ur = (tree[0] + length, tree[1])
        lr = (bl[0] + length, bl[1])
        if (ur in trees and lr in trees):
            squares += 1
print('Part 1: ' + str(squares))

# Now for part 2
# Two passes: one for non-rotated, one for rotated.
# Makes the filtering easier.  Assuiming only a <90 degree rotation clockwise 
# from non-rotated
# squares = 0
# for tree in trees:
#     bls = [x for x in trees if (x[0] == tree[0] and x[1] > tree[1])]
#     for bl in bls:
#         length = bl[1] - tree[1]
#         ur = (tree[0] + length, tree[1])
#         lr = (bl[0] + length, bl[1])
#         if (ur in trees and lr in trees):
#             squares += 1
for tree in trees:
    bls = [x for x in trees if (x[0] < tree[0] and x[1] > tree[1])]
    for bl in bls:
        x_dist = abs(bl[0] - tree[0])
        y_dist = abs(bl[1] - tree[1])
        ur = (tree[0] + y_dist, tree[1] + x_dist)
        lr = (bl[0] + y_dist, bl[1] + x_dist)

        if (ur in trees and lr in trees):
            squares += 1
print('Part 2: ' + str(squares))

