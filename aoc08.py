import math
f = open('aoc08.txt','rt')
raw_input = []
for line in f:
    raw_input += [line.strip()]
f.close()
seed = raw_input[0].split(': ')[1]
pw_start_index = int(raw_input[1].split(': ')[1])
pw_length = int(raw_input[2].split(': ')[1])
...

def getFromSeed(seed, currentIndex):
    if currentIndex < len(seed):
        return seed[currentIndex]
    step = (1 + math.isqrt(1 + 8 * (currentIndex - len(seed)))) // 2
    triangle_index = step * (step + 3) // 2
    prevIndex = triangle_index + len(seed) - 2 - currentIndex
    return getFromSeed(seed, prevIndex)

password = ''
for x in range(pw_length):
    password += getFromSeed(seed, pw_start_index + x - 1)   # The example is 1-index, not 0-index
print('Part 1: ' + password)

# Now for part 2
offset = 100000000000000
password = ''
for x in range(pw_length):
    password += getFromSeed(seed, offset + pw_start_index + x - 1)   # The example is 1-index, not 0-index
print('Part 2: ' + password)
