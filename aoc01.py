f = open('aoc01.txt','rt')
raw_input = []
for line in f:
    raw_input += [line.strip()]
f.close()
seen = {}
for line in raw_input:
    if line in seen:
        seen[line] += 1
    else:
        seen[line] = 1
seen = dict(sorted(seen.items(), key = lambda item: item[1], reverse=True))
seen_list = list(seen)
part1 = int(seen_list[0]) * int(seen_list[1]) * int(seen_list[2])
print('Part 1: ' + str(part1))

# Now sort the other way
seen = dict(sorted(seen.items(), key = lambda item: item[1]))
seen_list = list(seen)
part2 = int(seen_list[0]) * int(seen_list[1]) * int(seen_list[2])
print('Part 2: ' + str(part2))