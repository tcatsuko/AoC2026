import networkx as nx
from itertools import product



f = open('aoc06.txt','rt')
raw_input = []
for line in f:
    raw_input += [line.strip()]
f.close()

G = nx.Graph()
for line in raw_input:
    node1, connections = line.split('-')
    connections = connections.split(',')
    for connection in connections:
        G.add_edge(node1, connection)
center_node = nx.center(G)
print('Part 1: ' + center_node[0])

def find_corners(G):
    corners = []
    for node in G.nodes():
        if len(list(nx.neighbors(G, node))) == 2:
            corners += [node]
    return corners


# This code from StackOverflow -- generates all possible points given a coordinate and
# a manhattan distance
def generateManhattanPoints(x, y, r):
    points = []
    for offset in range(r):
        inv_offset = r - offset
        points.append((x + offset, y + inv_offset))
        points.append((x + inv_offset, y - offset))
        points.append((x - offset, y - inv_offset))
        points.append((x - inv_offset, y + offset))
    return points

def get_coord_list(node):
    # From the puzzle input
    node1 = (47, 30)
    node2 = (29, 59)
    node3 = (56, 35)
    n1_dist = nx.shortest_path_length(G, node, '1')
    n2_dist = nx.shortest_path_length(G, node, '2')
    n3_dist = nx.shortest_path_length(G, node, '3')
    return ( set(generateManhattanPoints(node1[0], node1[1], n1_dist)) & set(generateManhattanPoints(node2[0], node2[1], n2_dist)) & set(generateManhattanPoints(node3[0], node3[1], n3_dist)))

def get_final_coords(node, corner_ids, corner_coords):
    corner1, corner2, corner3, corner4 = corner_ids
    cc_1, cc_2, cc_3, cc_4 = corner_coords
    dist1 = nx.shortest_path_length(G, node, corner1)
    dist2 = nx.shortest_path_length(G, node, corner2)
    dist3 = nx.shortest_path_length(G, node, corner3)
    dist4 = nx.shortest_path_length(G, node, corner4)
    return (set(generateManhattanPoints(cc_1[0], cc_1[1], dist1)) & set(generateManhattanPoints(cc_2[0], cc_2[1], dist2)) & set(generateManhattanPoints(cc_3[0], cc_3[1], dist3)) & set(generateManhattanPoints(cc_4[0], cc_4[1], dist4)))

corners = find_corners(G)
# Find size of the square
corner1 = corners[0]
side_length = len(G.nodes())
for node in corners[1:]:
    if nx.shortest_path_length(G, corner1, node) < side_length:
        side_length = nx.shortest_path_length(G, corner1, node)


# Determine what the diagonals are
for node in corners[1:]:
    if nx.shortest_path_length(G, corner1, node) != side_length:
        diagonals = [corner1, node]
        break

corner3 = diagonals[1]
corners.remove(corner1)
corners.remove(corner3)
corner2 = corners[0]
corner4 = corners[1]

# Now determine the transformed coordinates of the corners

for x, y in product(get_coord_list(corner1), get_coord_list(corner2)):
    if (x[0] == y[0] and abs(x[1] - y[1]) == side_length) or (abs(x[0] - y[0]) == side_length and x[1] == y[1]):
        corner_coord_1 = x
        corner_coord_2 = y

for x, y in product(get_coord_list(corner3), get_coord_list(corner4)):
    if (x[0] == y[0] and abs(x[1] - y[1]) == side_length) or (abs(x[0] - y[0]) == side_length and x[1] == y[1]):
        corner_coord_3 = x
        corner_coord_4 = y
corner_ids = (corner1, corner2, corner3, corner4)
corner_coords = (corner_coord_1, corner_coord_2, corner_coord_3, corner_coord_4)
final_coord = list(get_final_coords('2026', corner_ids, corner_coords))[0]
print('Part 2: ' + str(final_coord[0]) + ',' + str(final_coord[1]))

