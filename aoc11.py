from math import inf
from collections import Counter
f = open('aoc11.txt','rt')

raw_input = []
for line in f:
    raw_input += [line.strip()]
f.close()
acc = 2026

for line in raw_input:
    split_line = line.split()
    if 'if' in line:
        # Work on the operation
        op1 = split_line[2]
        op = split_line[3]
        op2 = split_line[4]
        
        test = split_line[7]
        value = split_line[8]
        if test == '>':
            if acc > int(value):
                if op == '-':
                    acc = int(op1) - acc
                else:
                    acc += int(op2)
        else:
            if acc < int(value):
                if op == '-':
                    acc = int(op1) - acc
                else:
                    acc += int(op2)
    else:
        op1 = split_line[2]
        op = split_line[3]
        op2 = split_line[4]

        if op == '-':
            acc = int(op1) - acc
        else:
            acc += int(op2)
print('Part 1: ' + str(acc))


# Taking an idea from reddit
# [low, high, count]
# transformation -> normalization if a range is split (has < or > in instruction)
seed = 10**30
ranges = [(-inf, inf, 1)]
for line in raw_input:
    new_ranges = []
    if 'if' not in line:
        split_line = line.split()
        op1 = split_line[2]
        op = split_line[3]
        op2 = split_line[4]
        for r in ranges:
            if op == '+':
                new_range = (r[0] + int(op2), r[1] + int(op2), r[2])
            else:
                low_side = int(op1) - r[0]
                high_side = int(op1) - r[1]
                new_range = (min(low_side, high_side), max(low_side, high_side), r[2])
                #new_range = (int(op1) - r[1], int(op1) - r[0], r[2])
            new_ranges += [new_range]
            
    else:
        split_line = line.split()
        op1 = split_line[2]
        op = split_line[3]
        op2 = split_line[4]
        test = split_line[7]
        cd = split_line[8]
        if test == '<':
            for r in ranges:
                if r[0] < int(cd) <= r[1]:
                    new_ranges += [(int(cd), r[1], r[2])]
                    if op == '-':
                        new_low = int(op1) - (int(cd) - 1) 
                        new_high = int(op1) - r[0]
                        new_ranges += [(min(new_low, new_high), max(new_low, new_high), r[2])]
                        # new_ranges += [(new_low, new_high, r[2])]
                    else:
                        new_low = r[0] + int(op2)
                        new_high = (int(cd) - 1) + int(op2)
                        new_ranges += [(min(new_low, new_high), max(new_low, new_high), r[2])]
                elif int(cd) > r[1]:
                    if op == '+':
                        new_low = r[0] + int(op2)
                        new_high = r[1] + int(op2)
                        new_ranges += [(min(new_low, new_high), max(new_low, new_high), r[2])]
                        # new_ranges += [(r[0] + int(op2), r[1] + int(op2), r[2])]
                    else:
                        new_low = int(op1) - r[0]
                        new_high = int(op1) - r[1]
                        new_ranges += [(min(new_low, new_high), max(new_low, new_high), r[2])]
                        #new_ranges += [(int(op1) - r[1], int(op1) - r[0], r[2])]
                else:
                    new_ranges += [r]
        else:
            for r in ranges:
                if r[0] <= int(cd) < r[1]:
                    new_ranges += [(r[0], int(cd), r[2])]
                    if op == '-':
                        new_low = int(op1) - r[1]
                        new_high = int(op1) - (int(cd) + 1)
                        new_range = (min(new_low, new_high), max(new_low, new_high), r[2])
                        new_ranges += [(min(new_low, new_high), max(new_low, new_high), r[2])]
                        # new_ranges += [(new_low, new_high, r[2])]
                    else:
                        new_low = int(cd) + 1 + int(op2)
                        new_high = r[1] + int(op2)
                        new_ranges += [(min(new_low, new_high), max(new_low, new_high), r[2])]
                elif int(cd) < r[0]:
                    if op == '+':
                        new_low = r[0] + int(op2)
                        new_high = r[1] + int(op2)
                        new_ranges += [(min(new_low, new_high), max(new_low, new_high), r[2])]
                        # new_ranges += [(r[0] + int(op2), r[1] + int(op2), r[2])]
                    else:
                        new_low = int(op1) - r[0]
                        new_high = int(op1) - r[1]
                        new_range = (min(new_low, new_high), max(new_low, new_high), r[2])
                        # new_range = (int(op1) - r[1], int(op1) - r[0], r[2])
                        new_ranges += [(min(new_low, new_high), max(new_low, new_high), r[2])]
                else:
                    new_ranges += [r]
    pts = Counter()
    for r in new_ranges:
        if r[0] <= r[1]:
            pts[r[0]] += r[2]
            pts[r[1] + 1] -= r[2]
        start = None
        count = 0
        ranges = []
        for cur, cnt in sorted(pts.items()):
            if count != 0:
                ranges.append((start, cur - 1, count))
            start = cur
            count += cnt
    ...
for r in ranges:
    if r[0] == 2026:
        part2 = r[2]
print('Part 2: ' + str(part2)) 