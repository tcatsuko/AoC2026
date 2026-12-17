import networkx as nx
f = open('test_aoc12.txt','rt')
raw_input = []
for line in f:
    raw_input += [line.strip()]
f.close()
# Now to build the data structures
mundanes = {}
recursives = {}
for line in raw_input:
    if 'Room' in line:
        mundane = []
        recursive = []
        split_line = line.split()
        room_name = split_line[1][1]
        ...