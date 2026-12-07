f = open('aoc04.txt','rt')
raw_input = []
for line in f:
    raw_input += [line.strip()]
f.close()

def find_length(barcode):
    # Find the minimum length
    min_length = len(set(barcode) - {'?'})
    if min_length <= 1:
        # This is all '?' or just one color
        return 1
    
    for length in range(min_length, len(barcode) + 1):
        # Need to add the '+1' to ensure we are including the length of the barcode
        if validate_length(barcode, length):
            return length
    return 1
        
def validate_length(barcode, length):
    for i, color in enumerate(barcode):
        if color != '?':
            for j in range(i, len(barcode), length):
                if (barcode[j] == color or barcode[j] == '?'):
                    # The color should always appear at the same relative position.  
                    # Or if it's '?' we can assume we can swap that color.
                    continue
                else:
                    return False
    return True

# Part 1
# Loop over each barcode
total_instructions = 0
for barcode in raw_input:
    total_instructions +=  find_length(barcode)
print('Part 1: ' + str(total_instructions))

# Part 2
# Looks like you just have to concatenate the input
barcode = ''.join(raw_input)
total_instructions = find_length(barcode)
print('Part 2: ' + str(total_instructions))
